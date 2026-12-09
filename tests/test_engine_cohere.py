"""Opt-in `cohere` engine (Cohere Transcribe 2): selection, refusals, windows, mapping.

Deterministic: the model and processor are fakes and `torch` is a stand-in in
`sys.modules`, so nothing is downloaded and no network is touched.
"""

from __future__ import annotations

import contextlib
import itertools
import sys
import wave
from types import SimpleNamespace

import numpy as np
import pytest

from textflowkit.core import engine as engine_mod
from textflowkit.core.engine import (
    COHERE_MISSING,
    CohereEngine,
    engine_default_model,
    engine_model_names,
    get_engine,
    plan_cohere_windows,
    validate_engine,
    validate_engine_options,
    validate_model,
)
from textflowkit.core.model import WordTiming

RATE = 16000


def _write_wav(path, samples: np.ndarray, rate: int = RATE, channels: int = 1) -> None:
    data = (np.clip(samples, -1, 1) * 32767).astype(np.int16)
    if channels == 2:
        data = np.repeat(data, 2)
    with wave.open(str(path), "wb") as out:
        out.setnchannels(channels)
        out.setsampwidth(2)
        out.setframerate(rate)
        out.writeframes(data.tobytes())


class _FakeInputs(dict):
    def to(self, *args, **kwargs):
        return self


class _FakeProcessor:
    """Returns one word per call, 0.5-0.9 s into the window, and records calls."""

    def __init__(self) -> None:
        self.calls: list[dict] = []

    def apply_transcription_request(self, audio, language=None, transcript_mode="verbatim"):
        self.calls.append({"samples": len(audio), "language": language, "mode": transcript_mode})
        return _FakeInputs(audio_chunk_index=[(0, None)], attention_mask="mask")

    def decode(self, sequences, skip_special_tokens=True, audio_chunk_index=None):
        return ["word."]

    def align_word_timestamps(self, texts, logits, mask, language=None, audio_chunk_index=None):
        n = len(self.calls)
        return [{"text": texts[0], "chunks": [
            {"text": f"w{n}.", "timestamp": (0.5, 0.9)},
            {"text": "", "timestamp": (1.0, 1.1)},          # empty text is dropped
            {"text": "x", "timestamp": (None, 1.2)},         # untimed word is dropped
        ]}]


class _FakeModel:
    device = "cpu"
    dtype = "float32"

    def generate(self, **inputs):
        assert inputs.get("return_alignment_logits") is True
        return SimpleNamespace(sequences=[1], alignment_logits="logits")


@pytest.fixture
def fake_torch(monkeypatch):
    monkeypatch.setitem(sys.modules, "torch", SimpleNamespace(inference_mode=contextlib.nullcontext))


def _engine_with_fakes(monkeypatch, **kwargs) -> tuple[CohereEngine, _FakeProcessor]:
    eng = CohereEngine(device="cpu", **kwargs)
    proc = _FakeProcessor()
    monkeypatch.setattr(eng, "_load", lambda: (proc, _FakeModel()))
    return eng, proc


# --------------------------------------------------------------------------
# names, models, options
# --------------------------------------------------------------------------


def test_cohere_is_a_named_engine_with_its_own_models():
    assert validate_engine("cohere") == "cohere"
    assert validate_engine("cohere-transcribe") == "cohere"
    assert engine_default_model("cohere") == "cohere-transcribe-2.0"
    assert engine_model_names("cohere") == ("cohere-transcribe-2.0", "cohere-transcribe-2.0-nano")
    assert validate_model("cohere-transcribe-2.0-nano", engine="cohere") == "cohere-transcribe-2.0-nano"
    with pytest.raises(ValueError, match="unknown model 'small' for engine 'cohere'"):
        validate_model("small", engine="cohere")


def test_the_default_engine_is_still_whistle():
    assert engine_mod.DEFAULT_ENGINE == "whistle"


def test_an_unsupported_language_is_refused_before_any_work():
    assert validate_engine_options("cohere", language="es") == "cohere"
    assert validate_engine_options("cohere", language=None) == "cohere"
    with pytest.raises(ValueError, match="does not support language 'sw'"):
        validate_engine_options("cohere", language="sw")


def test_a_missing_model_code_is_a_refusal_with_the_install_line(monkeypatch):
    monkeypatch.setattr(engine_mod, "_cohere_code_present", lambda: False)
    with pytest.raises(RuntimeError) as exc:
        engine_mod.ensure_engine_available("cohere")
    assert str(exc.value) == COHERE_MISSING
    assert '"textflowkit[cohere]"' in COHERE_MISSING
    assert "5.27.0" in COHERE_MISSING
    with pytest.raises(ValueError, match=r"textflowkit\[cohere\]"):
        engine_mod.require_engine("cohere")


def test_bad_options_are_refused():
    with pytest.raises(ValueError, match="unknown model"):
        CohereEngine(model="small")
    with pytest.raises(ValueError, match="transcript_mode"):
        CohereEngine(transcript_mode="tidy")
    with pytest.raises(TypeError, match="unknown Cohere options: fp16"):
        get_engine("cohere", fp16=True)


def test_get_engine_reuses_one_instance_per_configuration():
    a = get_engine("cohere", device="cpu", transcript_mode="clean")
    b = get_engine("cohere", model="cohere-transcribe-2.0", device="cpu", transcript_mode="clean")
    assert a is b and isinstance(a, CohereEngine)
    assert a.repo_id == "CohereLabs/cohere-transcribe-2.0"
    assert len(a.revision) == 40


# --------------------------------------------------------------------------
# windows
# --------------------------------------------------------------------------


def test_short_audio_is_one_window():
    audio = np.zeros(RATE * 10, dtype=np.float32)
    assert plan_cohere_windows(audio) == [(0, len(audio))]


def test_long_audio_is_cut_at_the_quiet_frame_and_covers_every_sample():
    rng = np.random.default_rng(0)
    audio = rng.uniform(-0.5, 0.5, RATE * 700).astype(np.float32)
    quiet = RATE * 292  # inside the last 15 s of the first 300 s window
    audio[quiet: quiet + RATE // 10] = 0.0
    spans = plan_cohere_windows(audio)
    assert spans[0][0] == 0 and spans[-1][1] == len(audio)
    assert all(a[1] == b[0] for a, b in itertools.pairwise(spans))
    assert all(end - start <= RATE * 300 for start, end in spans)
    assert quiet <= spans[0][1] <= quiet + RATE // 10


# --------------------------------------------------------------------------
# transcription mapping
# --------------------------------------------------------------------------


def test_words_get_window_offsets_and_metadata(tmp_path, monkeypatch, fake_torch):
    rng = np.random.default_rng(1)
    wav = tmp_path / "long.wav"
    _write_wav(wav, rng.uniform(-0.3, 0.3, RATE * 400).astype(np.float32))
    eng, proc = _engine_with_fakes(monkeypatch, transcript_mode="clean")
    transcript = eng.transcribe(wav, language="en")

    assert [c["mode"] for c in proc.calls] == ["clean", "clean"]
    assert [c["language"] for c in proc.calls] == ["en", "en"]
    words = [w for s in transcript.segments for w in s.words]
    assert [w.text for w in words] == ["w1.", "w2."]
    first_window_seconds = proc.calls[0]["samples"] / RATE
    assert words[0].start == pytest.approx(0.5)
    assert words[1].start == pytest.approx(first_window_seconds + 0.5)
    assert transcript.engine == "cohere-transcribe"
    assert transcript.language == "en"
    assert transcript.metadata["model"] == "cohere-transcribe-2.0"
    assert transcript.metadata["transcript_mode"] == "clean"
    assert transcript.metadata["device"] == "cpu"
    assert all(s.speaker is None for s in transcript.segments)


def test_audio_that_is_not_16k_mono_is_refused(tmp_path, monkeypatch, fake_torch):
    wav = tmp_path / "stereo.wav"
    _write_wav(wav, np.zeros(RATE, dtype=np.float32), channels=2)
    eng, _ = _engine_with_fakes(monkeypatch)
    with pytest.raises(RuntimeError, match="16 kHz mono"):
        eng.transcribe(wav)


def test_segments_split_at_pauses_and_sentence_ends():
    words = [
        WordTiming(0.0, 0.4, "Hello"), WordTiming(0.5, 0.9, "there."),
        WordTiming(2.5, 2.9, "Next"),  # 1.6 s pause
        WordTiming(3.0, 9.5, "long."), WordTiming(9.6, 10.0, "After"),  # sentence end after 6 s
    ]
    segments = engine_mod._segments_from_words(words)
    assert [s.text for s in segments] == ["Hello there.", "Next long.", "After"]
    assert segments[1].start == 2.5 and segments[1].end == 9.5


def test_capabilities_list_the_cohere_engine_and_extra():
    from textflowkit.ui.capabilities import capabilities

    caps = capabilities()
    assert "cohere" in caps["engines"]
    assert caps["engine_models"]["cohere"] == ["cohere-transcribe-2.0", "cohere-transcribe-2.0-nano"]
    assert any(e["name"] == "cohere" and e["extra"] == "cohere" for e in caps["extras"])


@pytest.mark.parametrize("offline", ["1", ""])
def test_the_offline_switch_means_local_cache_only(monkeypatch, offline):
    seen: list[dict] = []

    class _Loader:
        @staticmethod
        def from_pretrained(repo, **kwargs):
            seen.append({"repo": repo, **kwargs})
            return SimpleNamespace(to=lambda device: SimpleNamespace(eval=lambda: "model"))

    hf_logging = SimpleNamespace(disable_progress_bar=lambda: None)
    monkeypatch.setitem(sys.modules, "torch", SimpleNamespace(float32="f32", bfloat16="bf16"))
    monkeypatch.setitem(sys.modules, "transformers", SimpleNamespace(
        AutoProcessor=_Loader, AutoModelForSpeechSeq2Seq=_Loader))
    monkeypatch.setitem(sys.modules, "transformers.utils", SimpleNamespace(logging=hf_logging))
    monkeypatch.setattr(engine_mod, "_cohere_code_present", lambda: True)
    monkeypatch.setenv("TEXTFLOWKIT_OFFLINE", offline)
    eng = CohereEngine(device="cpu")
    _, model = eng._load()
    assert model == "model"
    assert [x["local_files_only"] for x in seen] == [offline == "1"] * 2
    assert all(x["revision"] == eng.revision for x in seen)
    assert seen[1]["dtype"] == "f32"
