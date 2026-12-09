# TextFlowKit user manual — v0.1.20

v0.1.20 adds the optional Cohere Transcribe 2 engine and a byte-identical FFmpeg download mirror for the Windows installer build. For actual installer acceptance, immutable candidate identity, checksums and matching sources, see the versioned [WINDOWS-README.md](https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/WINDOWS-README.md), [WINDOWS-SHA256SUMS](https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/WINDOWS-SHA256SUMS) and [release assets](https://github.com/scottconverse/textflowkit/releases/tag/v0.1.20).

**Privacy:** v0.1.20 retains the existing opt-outs for pyannote usage metrics and Hugging Face telemetry
before optional imports; necessary downloads, gated-model authentication and Whistle
as the default engine remain functional. Website analytics, RUM and NEL are disabled.
Older artifacts do not change automatically. See the [privacy policy](privacy.md)
for the exact controls and necessary functional network traffic.

v0.1.20 adds an optional Cohere Transcribe 2 engine (`--engine cohere`) with word times, 14 languages and two pinned models, `cohere-transcribe-2.0` (default) and `cohere-transcribe-2.0-nano`. It needs the new `cohere` extra (torch, torchaudio and transformers 5.27.0 or later), is not part of `all` and is not bundled in the Windows installer. The Windows installer build now downloads its pinned FFmpeg from a byte-identical mirror; the bundled FFmpeg bytes, hash and notices are unchanged. Checkpoint, translation and browser-recovery fixes from v0.1.19, full-workspace AI comparison from v0.1.18 and contextual proofreading from v0.1.17 remain available. Whistle remains the default; no-telemetry controls, streaming and fonts 0.1.6 are unchanged. For actual installer acceptance, immutable candidate identity, checksums and matching sources, see the versioned [WINDOWS-README.md](https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/WINDOWS-README.md), [WINDOWS-SHA256SUMS](https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/WINDOWS-SHA256SUMS) and [release assets](https://github.com/scottconverse/textflowkit/releases/tag/v0.1.20).

TextFlowKit turns a local audio/video file or a supported media URL into a
timestamped transcript. It is a **self-hosted developer tool**, not a hosted
transcription website. The same core is available through the CLI, Python,
MCP, and a JSON HTTP adapter. It runs on native Windows (no WSL), macOS, and
Linux. The software is Apache-2.0 and provided **as is, without warranty**.

**v0.1.10 ships the local browser interface** (`textflowkit-ui`) in the core
package — a loopback-only workspace that reuses the same pipeline and job store
and adds no dependency beyond the `http` extra; on Windows a desktop shortcut is
available. See [section 7](#7-local-browser-interface). The engine, CLI, Python,
MCP, and HTTP surfaces are unchanged and there is no endpoint-breaking change.
**v0.1.9 made Whistle the default engine.** It is a CPU-only native CLI that needs
no PyTorch, so a fresh install stays small; `openai-whisper` moves to an optional
extra selected explicitly with `--engine whisper`. See
[section 2](#2-transcribe-one-file-or-url) and
[section 8](#8-whistle-the-default-engine).

![TextFlowKit shared-core architecture: five thin entry points feed one core. The CLI, Python API, MCP, HTTP API, and the local browser UI (a fifth door that mounts the existing HTTP app under /api and shares the same job store, adding transport only, not a new pipeline) sit above one core that acquires and decodes media, transcribes with the default Whistle engine or an explicitly selected openai-whisper/faster-whisper engine, keeps job state and resume checkpoints in an optional SQLite store, adds optional speaker or translation postprocessing, and publishes TXT, SRT, VTT, JSON, Markdown, and optional DOCX/PDF exports.](assets/architecture-overview.svg)

## 1. Install and check the machine

### Windows x86_64 installer (v0.1.20)

[Download Windows x64 setup](https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/TextFlowKit-0.1.20-windows-x64-setup.exe) · [Matching sources and notices](https://github.com/scottconverse/textflowkit/releases/tag/v0.1.20)

**Historical v0.1.19 publication receipt.** The published v0.1.19 Windows installer was built from immutable tag v0.1.19 (commit `4c57e6e`) and the exact published core wheel. The publication receipt records actual EXE installation in an isolated directory, installed version 0.1.19, native Whistle timed-speech selftest, privacy guards, browser workspace launch (HTTP 200 and version 0.1.19) and installed browser comparison/navigation checks. That receipt describes acceptance at publication time; it does not attest to v0.1.20 or a later owner upgrade. Unchanged dependency source/notice snapshots retain their original v0.1.13 filenames and hashes. See the release [WINDOWS-README.md](https://github.com/scottconverse/textflowkit/releases/download/v0.1.19/WINDOWS-README.md) and [WINDOWS-SHA256SUMS](https://github.com/scottconverse/textflowkit/releases/download/v0.1.19/WINDOWS-SHA256SUMS) for the publication receipt and checksums.

The per-user Windows x86_64 installer packages the existing browser workspace for core v0.1.20. The v0.1.20 installer must be built after tagged core publication, and its matching FFmpeg source and notice bundles must be distributed through the [v0.1.20 release](https://github.com/scottconverse/textflowkit/releases/tag/v0.1.20). The installed app requires no separately installed Python, WSL, or Docker. Its bundle includes private embeddable CPython, the UI and HTTP, export, and streaming dependencies, the pinned Whistle model and runtime, plus ffmpeg, ffprobe, and Node.

The setup is per user. It will create a Start Menu entry and offer an
optional desktop shortcut; opening either will start the local server and open the
browser UI at localhost. It is designed to need no administrator rights in normal
use, change no global `PATH`, and not auto-update. The prebundled Whistle assets
and media binaries mean local file jobs need no first-use asset download; URL
media still needs its normal network access. The default Whistle engine supports
only these seven advertised languages: `en`, `de`, `fr`, `es`, `it`, `nl`, and
`pl`.

Optional `openai-whisper`, Cohere Transcribe 2 and diarization dependencies are not bundled; those
documented optional features remain available to Python package users who install
and configure their dependencies separately. Streaming remains opt-in, and
physical browser microphone capture has not been verified. The installer is
designed to keep user data outside the application install folder and preserve it
on upgrade and uninstall. Before upgrading or uninstalling, use **Stop server**
and wait for the server to exit. The installer will block while it is running
rather than force-kill it; Stop server drains active jobs, so cancel a job first
if it should not finish.

The installer bundle includes third-party license and notice files,
including FFmpeg's LGPL notices and corresponding-source information. Matching dependency source snapshots and their checksums must accompany the release. Starting with v0.1.20, the installer is Authenticode-signed by Scott Converse; Windows SmartScreen may still show a warning while a new release builds reputation. See the [install notes](install.md#windows-desktop-installer-v0120)
for its scope and status.

```mermaid
sequenceDiagram
    actor User
    participant Setup as Per-user Windows setup
    participant Runtime as Bundled private CPython
    participant Server as Local server on 127.0.0.1
    participant Browser as Browser UI
    participant Core as Existing TextFlowKit core
    participant Data as Per-user data outside install folder
    User->>Setup: Install for this Windows user
    Setup->>Runtime: Place private runtime and bundled components
    User->>Runtime: Open Start Menu or optional desktop shortcut
    Runtime->>Server: Start local UI server
    Server-->>Browser: Open UI at localhost
    Browser->>Server: Send UI requests over loopback
    Server->>Core: Run the existing shared pipeline
    Core->>Data: Store jobs, uploads, transcripts, and outputs
```

The existing Python install remains the documented route for development and
integrations:

Install Python 3.10 or later and `ffmpeg`/`ffprobe` on `PATH`. For a standard
CPU setup, install the current release wheel from GitHub. TextFlowKit is published
on GitHub only from v0.1.20; PyPI stays at 0.1.19.

```bash
python -m pip install "textflowkit[export,mcp,http] @ https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/textflowkit-0.1.20-py3-none-any.whl"
textflowkit --version
textflowkit doctor
textflowkit selftest
```

The `export` extra installs DOCX support and a separate `textflowkit-fonts`
package for offline multilingual PDFs. Omit extras you do not need. `doctor`
reports tools, optional package presence from distribution metadata, and compute device. Optional package presence does not validate backend imports or runtime operation; use `selftest` for an actual engine check. `selftest` defaults to
Whistle: it runs a real transcription of bundled synthetic speech and
checks for a known word, normalizing the fixture to the engine's native sample
rate; it downloads Whistle's pinned binary and model on first use. `selftest
--engine whisper --model tiny` checks the openai-whisper torch stack instead.

**Existing Windows AMD ROCm installation:** do not use the generic install
command above if you already have a working ROCm PyTorch build. Normal pip
resolution can replace that build with CPU torch. Follow the
[native-Windows ROCm instructions](install.md#amd-gpu-support-rocm--no-wsl-required)
instead. The general [install notes](install.md) also cover JavaScript runtime
selection for yt-dlp, GPU checks, and optional diarization dependencies.

## 2. Transcribe one file or URL

```bash
textflowkit transcribe meeting.mp4 --formats json,srt,txt --output-dir transcripts
textflowkit transcribe meeting.mp4 --engine whisper --model small --formats json,srt,txt --output-dir transcripts
textflowkit transcribe 'https://www.youtube.com/watch?v=EXAMPLE' --formats json,srt --output-dir transcripts
```

The default formats are JSON, SRT, and TXT. Other supported outputs are VTT,
Markdown, DOCX, and PDF. Output filenames include a job identifier so separate
runs do not silently overwrite one another. JSON is the full-fidelity format:
it retains segment timing, source text, optional speaker/translation fields,
and word timings from the engine. `duration` represents the decoded audio length,
including trailing silence, rather than the end of the last spoken segment.

To print only rendered text instead of writing files:

```bash
textflowkit transcribe meeting.mp4 --stdout --stdout-format txt
```

Platform links are acquired through yt-dlp and can stop working as sites
change their access rules. Of the 13 recognized platforms, only YouTube has a
maintained live URL release check; the others are not independently verified
on every release. See [sources and limitations](sources.md).

`--engine` chooses the speech engine. The default is `whistle` (a CPU-only
native CLI that needs no torch — see
[section 8](#8-whistle-the-default-engine)). `--engine whisper` selects
`openai-whisper` on the torch stack — ROCm
on AMD, CUDA on NVIDIA, CPU otherwise.
and `--engine faster-whisper` is an opt-in CPU/Mac engine; it needs
`pip install "textflowkit[faster-whisper] @ https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/textflowkit-0.1.20-py3-none-any.whl"` and is not a ROCm replacement.
`--engine cohere` is the opt-in Cohere Transcribe 2 engine on the torch stack; it
needs `pip install "textflowkit[cohere] @ https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/textflowkit-0.1.20-py3-none-any.whl"` (see the
[install notes](install.md#optional-engine-cohere-transcribe-2)). The
`whisper` extra (`pip install "textflowkit[whisper] @ https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/textflowkit-0.1.20-py3-none-any.whl"`) is required for the
openai-whisper engine. The same choice is available as `engine` on the MCP tools
(`transcribe_media`, `submit_batch_media`) and on the HTTP `/jobs` and
`/jobs/batch` request bodies. On every surface an unknown engine name, or a
missing extra, is rejected before anything is fetched — the install line above
when the extra is the reason: an exit code on the command line, `{"error": ...}`
over MCP, HTTP 422 over HTTP for a single submission. A **batch** is admitted
per item, so one item's unusable engine is that item's error — reported in place
with a zero-based `index` — and the other items are still queued. See
[install notes](install.md#optional-cpumac-engine-faster-whisper), including how
to keep an existing ROCm torch build.

Decoding runs under a wall-clock limit that applies in every mode, not only
production: `transcribe`, `batch`, the MCP server, and the HTTP adapter all
abort a decode that runs past it and report the setting to raise. The default
is 600 seconds. For a long recording, raise it before starting the process:

```powershell
$env:TEXTFLOWKIT_FFMPEG_TIMEOUT_SECONDS = '3600'
textflowkit transcribe long-meeting.mkv
```

```bash
export TEXTFLOWKIT_FFMPEG_TIMEOUT_SECONDS=3600
textflowkit transcribe long-meeting.mkv
```

The value is in seconds. See [adapter and production settings](adapters.md) for
the separate size and duration caps that only apply under the production
profile.

## 3. Batch and resume

Set a durable SQLite job store before relying on resume across process
restarts. In PowerShell:

```powershell
$env:TEXTFLOWKIT_DB = Join-Path $HOME 'textflowkit-jobs.db'
textflowkit batch meeting-a.mp4 meeting-b.mp4 --output-dir transcripts --resume
```

`--resume` reuses a matching checkpoint when the source and options still
match. Without `TEXTFLOWKIT_DB`, jobs are in memory and cannot survive a
process restart. The job executor bounds concurrent work; consult
[adapter and production settings](adapters.md) before running a service.

The durable store assumes **one owning process per database**. A CLI invocation
owns its store for the length of the command, so before it selects work to
resume it recovers rows left `pending` or `running` by a process that died:
those orphans have no worker, and without recovery a `--resume` reads them as
"already active" and refuses a job whose expensive work was saved. Run only one
process against a given `TEXTFLOWKIT_DB`; a second one would recover the first
one's live jobs. A recovery write that fails stops the command with an error
rather than continuing.

Resume preserves the completed transcript. Reusable work is validated and
rehydrated **before** any working-directory setup, so a setup failure (an
unusable work directory, a scratch directory that cannot be created) leaves the
previous durable checkpoint — including its finished transcript — intact for a
later retry instead of replacing it with an empty one. A changed local source is
still refused, and a stage is only ever listed as finished when it really is.

## 4. Export or inspect a saved transcript

```bash
textflowkit export transcript.json --format pdf --output transcript.pdf
textflowkit export transcript.json --format vtt --output transcript.vtt
```

PDF/DOCX requirements are checked **before** a new transcription job starts
when those formats are requested. If the optional `export` extra is missing,
the request fails with an installation hint rather than wasting a model run.
An existing JSON transcript can be re-rendered without retranscribing media.

SRT and WebVTT are wrapped for readability: a long segment becomes several
cues, no line is longer than about 42 characters, and no cue has more than two
lines. Cue times come from the source-language word timings when the segment
has them and they name the text being shown. A translation cannot use them -
its word timings describe the original speech - so its cue times are estimated
from the segment's own interval, and an imported transcript with no word
timings is estimated the same way. Wrapping is a readability change only: it
never rewrites, reorders, or drops text, and it does not realign words.

A speaker label repeats on every cue. In SRT the label is visible text, so it
counts toward that line's width and leaves the rest of the cue slightly
narrower; WebVTT carries the speaker as `<v ...>` markup, which is not visible
text and so is not counted. A label that is itself wider than the target, or
one containing line breaks, is kept whole rather than being shortened, which
can push a line past the target - text is never sacrificed to the width.

## 5. Python API

```python
from textflowkit import transcribe

result = transcribe("meeting.mp4", formats=["json", "srt"])
print(result.transcript.duration)
print(result.transcript.text)
for segment in result.transcript.segments:
    for word in segment.words:
        print(word.start, word.end, word.text)
```

`engine` defaults to the product default (Whistle) and a `model=None` resolves to
that engine's own model. To use the torch engine, name it and its model explicitly:
`transcribe("meeting.mp4", engine="whisper", model="small")`.

`transcribe()` returns a `TranscribeResult` with `transcript` and `outputs`.
Pass `output_dir=` to write files, or omit it to keep only the Python result.
Saved JSON and Python results always retain source-language word timings.
If segment text was translated, its word timings still refer to the original
speech, **not** to individual translated words. Subtitle cue times follow the
same distinction: they come from the word timings for source text and are
estimated from the segment's interval otherwise.

Every `Segment` also carries a `hidden` flag, `False` by default. It is the
caller's annotation, not engine output: `transcribe()` never sets it. A hidden
segment stays in `Transcript.segments`, in `to_dict()`/`to_json()`, in canonical
saved JSON, and in a JSON export; it is omitted from `Transcript.text`, from the
TXT, SRT, VTT, Markdown, DOCX, and PDF exports, and from retrieval pages and
searches. So a span can be suppressed (an off-topic aside, a section under
review) without editing or dropping the underlying data.

**JSON is an archive, not a redaction.** Because the canonical JSON keeps every
segment, a saved or exported `.json` transcript still contains hidden text, and
`include_words=false` removes only word arrays - it is not a privacy filter. To
produce a shareable copy that omits hidden segments, build one from the visible
segments and serialize that copy; do not mutate the stored transcript:

```python
from dataclasses import replace
from textflowkit import Transcript

original = Transcript.load_json("transcript.json")   # canonical, unchanged
publication = replace(
    original, segments=[s for s in original.segments if not s.hidden]
)
publication.save_json("publication.json")            # hidden segments removed here
```

Review `source` and `metadata` on that copy separately before sharing: they may
name a path, URL, or other detail you do not intend to publish.

## 6. MCP and HTTP integrations

An AI harness can launch `textflowkit-mcp` as a stdio process, or connect to
its Streamable HTTP endpoint. A software product can use `textflowkit-http`.
Both adapters submit jobs, return a job ID, and let clients poll or retrieve
results without holding a long request open.

```bash
textflowkit-mcp
textflowkit-http --host 127.0.0.1 --port 8767
```

The first command is for a harness to launch; run the HTTP command separately
when using its JSON API. Example PowerShell client:

```powershell
$base = 'http://127.0.0.1:8767'
$body = @{ source = 'C:\media\meeting.mp4' } | ConvertTo-Json
$job = Invoke-RestMethod -Method Post -Uri "$base/jobs" -ContentType 'application/json' -Body $body
do {
    Start-Sleep -Seconds 1
    $status = Invoke-RestMethod "$base/jobs/$($job.id)"
} while ($status.state -notin @('done', 'error', 'cancelled'))
if ($status.state -ne 'done') { throw "Job ended: $($status.state) $($status.error)" }
Invoke-RestMethod "$base/jobs/$($job.id)/transcript?include_words=true"
```

HTTP and MCP **JSON reads omit word timings by default** to keep responses
small. Set `include_words=true` to receive them. This changes only the read
response: saved JSON, SQLite job records, and resume checkpoints still hold
the words. When the transcript has been translated, the words still refer to
the original spoken language, not to individual translated words.

The two adapters return JSON differently, and the difference matters to a
client that pages. **HTTP** returns an object with a `transcript` field holding
the canonical object for the selected page; **MCP** returns the transcript as a
JSON **string** in its `content` field, which the caller parses. Both report the
same page counts (`total_segments`, `offset`, `returned`, `has_more`), but only
MCP adds a human-readable `next` instruction; an HTTP JSON client computes the
next offset as `offset + returned` and keeps the same time range. HTTP **text**
responses (txt, srt, vtt, md) contain only the rendered text and no paging
metadata at all, so page a long transcript with `format=json` first.

For long transcripts, use `offset`/`limit`, `start`/`end`, or search rather than
returning everything at once. See the complete [adapter guide](adapters.md) for
MCP harness configuration, all routes/tools, batching, cancellation, paging, and
production settings.

The HTTP server is local-only by default. Do not expose it on a network
without the documented authentication/TLS gateway, input/output boundaries,
and SSRF-filtering egress proxy. A long `openai-whisper` model call cancels
cooperatively at its next stage boundary, not immediately; a Whistle run
terminates its owned child process promptly between clips (see
[section 8](#8-whistle-the-default-engine)). MCP and HTTP jobs decode
under the same `TEXTFLOWKIT_FFMPEG_TIMEOUT_SECONDS` wall-clock limit as the CLI
(see [transcribe one file or URL](#2-transcribe-one-file-or-url)).

With `TEXTFLOWKIT_INPUT_ROOT` set, confined inputs must be self-contained
media: the decode is restricted to FFmpeg's self-contained starting formats
(`wav`, `mp3`, `mov`/`mp4`/`m4a`, `matroska`/`webm`, `ogg`, `flac`, `aac`), so
a local playlist or manifest (HLS/M3U, MPEG-DASH, an ffmpeg concat script) is
refused — it names other files the decoder would otherwise open outside the
reach of that root. The `ffprobe` duration check is restricted the same way.
See the [adapter guide](adapters.md#input-paths-unconfined-by-default) and
[SECURITY.md](../SECURITY.md) for the exact guarantee and its limits.

## 7. Local browser interface

For point-and-click use there is a browser workspace that runs on this machine
only. It **ships in the core package as of v0.1.10** — a regular install of the
current release carries the `textflowkit-ui` command. It is a separate entry
point from the developer HTTP API, reuses the same pipeline and job store, and is
served on loopback only.

```bash
python -m pip install "textflowkit[http,export] @ https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/textflowkit-0.1.20-py3-none-any.whl"
textflowkit-ui
```

It needs the `http` extra (which supplies FastAPI and uvicorn) and adds **no new
dependency of its own**. The `export` extra above is only for the DOCX/PDF
download formats; omit it if you do not need them.

**This is a local app, not a public website.** The [landing page](https://www.textflowkit.org/)
is static documentation served by Cloudflare Pages; it does **not** run the
transcription engine and offers no upload form. This workspace exists only on the
machine that installed it.

![TextFlowKit local browser interface request flow: the operator opens the workspace from a desktop shortcut or the textflowkit-ui command, which launches a loopback-only server on 127.0.0.1 that holds an exclusive owner lock on the durable SQLite database; the operator drops a file or pastes a URL, a file is streamed to a per-user upload folder capped at 2 GiB by default; both become a submission through the same shared submission contract the CLI, MCP, and HTTP doors use, writing a durable job that runs through the shared core (Whistle by default or an explicit optional engine) decoding with ffmpeg and transcribing on this machine; a finished transcript is searchable, copyable, downloadable in a fixed format list, and playable with the browser's native player on the currently selected media.](assets/local-ui-flow.svg)

`textflowkit-ui` binds `127.0.0.1` (never off the machine, regardless of
`TEXTFLOWKIT_ALLOW_REMOTE`), opens your browser once the server is actually
serving, and stops with Ctrl+C. Options: `--port` (a free port is chosen and
reserved if the preferred one is taken), `--no-browser`, and `--version`.

On Windows the normal operator path is the desktop shortcut, created only when
you ask for it and only by you:

```powershell
textflowkit-ui --create-shortcut                 # Start Menu entry (pythonw, no console)
textflowkit-ui --create-shortcut --shortcut-dir 'C:\path\to\folder'
```

The shortcut uses Windows PowerShell and needs no `pywin32`. Under `pythonw`
there is no console, so a startup failure is written to a log file under the
per-user data directory and shown in a message box rather than failing silently.

- **Drop a file or paste a URL**, then press Transcribe. Files are streamed to a
  per-user durable folder, capped at 2 GiB by default
  (`TEXTFLOWKIT_UI_MAX_UPLOAD_BYTES` overrides it); the workspace shows the limit
  and refuses a larger file before uploading.
- The browser URL field accepts HTTP/HTTPS URLs. Use the file picker for local
  files; the Python/CLI/developer APIs still accept local paths. If submission
  is refused after upload (for example, a busy queue), correct the issue and
  press Transcribe again to reuse that staged upload. Choosing another source
  clears the staged selection. Late upload or submission acknowledgments cannot
  replace a newer source selection; an accepted older job remains in Recent jobs.
- If transcript retrieval fails, reopen that completed job from Recent jobs to
  retry. Search responses belong to the selected job and current query; terminal
  job errors and cancellations are announced once through the polite workspace
  status region. Real screen-reader acceptance remains a separate check.
- **Durable by default, with cancel and resume.** Jobs and checkpoints live under
  `%LOCALAPPDATA%\TextFlowKit\ui` on Windows (the conventional per-user data
  directory elsewhere). An explicit `TEXTFLOWKIT_DB` / `TEXTFLOWKIT_WORK_ROOT` /
  `TEXTFLOWKIT_OUTPUT_ROOT` already in your environment is honoured unchanged.
  You can cancel a running job from the workspace, and a durable job can be
  resumed later.
- **One process per database.** A second UI launched against the same database
  opens the UI already running instead of starting a competing server. To stop a
  running UI you started from a shortcut, use **Stop server** in the footer: it
  **drains** — it waits for the current jobs to finish, then stops (saved progress
  is kept and resumable). It does **not** auto-cancel a running job; cancel that
  job first if you want to stop it early. **Do not point two processes at one
  database file.**
- **Download** a finished transcript as TXT, Markdown, SRT, VTT, JSON, DOCX, or
  PDF from a fixed list (DOCX/PDF need the `export` extra). The browser workspace
  never sets a cookie, never loads a CDN asset, and sends no telemetry; the
  session token lives only in the page.
- **Playback** uses the browser's native player on the **currently selected**
  media, so which files play depends on what that browser can decode. It is a
  convenience preview, not a format guarantee, and it does not transcode.
- **What does and does not leave the machine.** The page itself loads no external
  asset and no analytics, and transcription runs locally by default. Network is
  used in a few cases: a **URL source** is downloaded from the internet, an
  engine's **model** may be downloaded on first use, and **remote or cloud
  translation** (see the advanced options) sends the transcript text to that
  backend. With local media and a local translation model, no transcript leaves
  the machine.

**Verification limit.** The browser workspace is covered by an automated suite,
and its behavior was proved on a native **Windows** machine in a real browser. No
live optional-backend (translation/diarization) run through the UI is claimed,
and no live Linux or macOS UI run was performed here — those platforms are
covered by automated tests only.

### 7.1 Live microphone streaming (opt-in, introduced in v0.1.11)

![Optional Windows x86_64 streaming: bounded PCM passes through an authenticated loopback WebSocket to an ephemeral StreamingSession and one owned native child; incremental events return, finish flushes to a canonical Transcript, and cancel releases the session. No durable job or resume; off by default; physical microphone capture not verified; the public site serves no streams.](assets/live-streaming-flow.svg)

This separate live path bypasses durable job submission; the file/URL job
diagrams describe the existing standalone workflow.

On **Windows x86_64 only**, the workspace can also transcribe a **live microphone**: set
`TEXTFLOWKIT_STREAMING=1` before launching, then open the example the launcher
prints at `http://127.0.0.1:<port>/api/streaming-example` and press **Start
microphone**. Nothing connects and no microphone is requested until you click;
**Stop and finish** stops the microphone at once and asks the worklet for its last
partial audio in a single atomic step, waits for the worklet to confirm it, sends
it, and only then finalizes — so no audio is sent after the session is told to
finish. If the worklet does not confirm in time the stop is reported as an error
and the session is cancelled, never shown as a clean finish. **Cancel** releases
the microphone and closes the session at once. The page is served by
this process only — no CDN, no analytics — and the audio goes to the local server
and nowhere else.

It is **off by default**: with the switch unset the endpoint
does not exist. It needs the `streaming` extra
(`python -m pip install "textflowkit[streaming] @ https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/textflowkit-0.1.20-py3-none-any.whl"`). This is a capability of the
**servers**, not the command-line `textflowkit` tool — the CLI never opens a
microphone. See [streaming.md](streaming.md) for the full contract and the
programmatic API.

Local native English PCM streams ran for 65 s and 300 s, and a separate 12 s UI
WebSocket run used prerecorded PCM fed at real time. Browser lifecycle and
resampling checks used fake audio; **physical microphone capture was not verified**.
Live Linux/macOS and six non-English native languages were not exercised. Existing
standalone defaults and platform support are unchanged; the public site is static
documentation and does not accept streams.

## 8. Whistle, the default engine

Whistle is the default engine in v0.1.9. It is a native CPU-only CLI that needs
no PyTorch; `openai-whisper` remains available as an explicit opt-in engine.

![Whistle bounded block run and durable resume: a decoded PCM WAV is split into 11-second cores with up to 2 seconds of context (each clip ≤ 15 s), each core runs as one owned child with forced telemetry-off flags, a partial checkpoint is written after each core, and a resume validates the source and decoded-WAV hashes then re-runs only the unfinished cores.](assets/whistle-resume.svg)

- **CPU only, no torch.** Whistle runs a pinned native binary and downloads one
  pinned model on first use (about 17 MB). A request naming a GPU device (`cuda`,
  `mps`) is refused, and the message names the explicit `whisper` engine as the
  way to get a GPU — the engine never switches itself.
- **Languages:** `en`, `de`, `fr`, `es`, `it`, `nl`, `pl`. Any other language is
  refused when the request is built, before any media is fetched.
- **Platforms:** Windows x86-64/arm64, Linux x86-64/arm64, Apple Silicon. **Intel
  Macs are not supported** — the refusal names the explicit `whisper` engine. No
  WSL is involved on Windows.
- **Long audio.** The run splits audio into 11-second cores with up to 2 seconds
  of context on each side, so each clip handed to the native CLI stays within its
  15-second decode ceiling (below the native 30-second limit). Per-clip words are shifted to absolute time. The **v0.1.13
  assembly policy** starts with midpoint ownership, then matches occurrences
  in shared context to correct double ownership and neither ownership caused by
  timestamp differences. It preserves real repetitions and leaves ambiguous
  recognition intact; it is not a guarantee that the recognizer captures every word.
  The shorter decode ceiling, shipped in v0.1.13, corrects reproduced speech
  omissions on 30-second inputs. Partials from the previous 26-second-core policy
  must be restarted; the engine refuses to mix the two window plans.
  Short interior gaps also receive a bounded second listen. The retry must match
  the words on both sides at nearby times before extra words are accepted; it
  does not rewrite the existing transcript or globally remove repeated words.
  Long pauses and retries without both anchors add nothing. At most two extra
  native calls occur per core, each using the same timeout and cancellation
  handling. Metadata records attempts and recovered words since the last resume.
- **Standalone streaming is not used.** The native `--audio-stream` mode failed its coverage
  and is never passed; only the standalone committed JSON output is read.
- **Resume.** With `TEXTFLOWKIT_DB` set, a long run writes a partial checkpoint
  after each clip. A resume checks the source and decoded-WAV hashes and the
  configuration, then re-runs only the clips that were not finished — the finished
  blocks' words are adopted as-is. The new assembly policy also saves raw boundary
  context (progress schema 2). Older schema-1 partial runs must be restarted;
  incompatible progress is refused, not silently reused. Completed jobs are
  unchanged. The durable store still assumes one owning process, as in
  [section 3](#3-batch-and-resume).
- **Cancellation.** A running Whistle run terminates its exact owned child
  process, bounded by a per-clip timeout and a bounded output cap, and always
  re-raises a cancellation. A single long `openai-whisper` model call is still
  cancellable only at its next stage boundary.
- **Telemetry.** Every Whistle child process is launched with
  `NEEDLE_TELEMETRY=0`, `DO_NOT_TRACK=1`, and `CI=1`, overriding a parent that
  opted in. The product ships no analytics, usage SDK, anonymous ids, or events,
  and there is no setting to turn them on. This applies the upstream documented
  gate; it does not claim the upstream binary's tracking code has been physically
  removed. `doctor` reports `whistle telemetry  disabled in child env`.
- **Offline.** Set `TEXTFLOWKIT_OFFLINE` to refuse any download (a missing asset
  raises; a present-but-corrupt asset is refused, never silently replaced). Set
  `TEXTFLOWKIT_MODELS_DIR` to choose where pinned assets live. `TEXTFLOWKIT_OFFLINE`
  governs the Whistle asset helper only: it downloads just pinned runtime/model
  assets, while media acquisition and optional translation may independently use
  the network. These downloads are not telemetry.
- **Doctor.** With no network, `doctor` reports the default engine, the Whistle
  platform and cache location, whether the model is cached, whether offline mode
  is on, and the telemetry gate. Optional extras are reported from installed
  distribution metadata without importing their backends. "Installed" means
  package presence; it does not validate imports or runtime operation.

**Honest verification boundary.** A local run transcribed a 4-hour
(14,407-second) recording on CPU into 555 clips, 34,596 words, and 2,875 segments
in 731 seconds, offline and with telemetry forced off; a separate two-process run
proved durable block resume. These are first local test numbers on one machine —
not a promise of universal performance, and not a claim that its accuracy equals
Whisper's. No human-scored word-error rate is claimed. The bundled self-test
passes with Whistle's own real speech output.

## 9. Release and help

- [v0.1.20 GitHub release](https://github.com/scottconverse/textflowkit/releases/tag/v0.1.20)
- [Core package 0.1.20 wheel](https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/textflowkit-0.1.20-py3-none-any.whl) (GitHub release only, not on PyPI) and [unchanged optional font package 0.1.6 on PyPI](https://pypi.org/project/textflowkit-fonts/0.1.6/)
- [Release verification procedure](release-checklist.md), [security policy](../SECURITY.md), and [issues](https://github.com/scottconverse/textflowkit/issues)

v0.1.20 adds an optional Cohere Transcribe 2 engine (`--engine cohere`) with word times, 14 languages and two pinned models, `cohere-transcribe-2.0` (default) and `cohere-transcribe-2.0-nano`. It needs the new `cohere` extra (torch, torchaudio and transformers 5.27.0 or later), is not part of `all` and is not bundled in the Windows installer. The Windows installer build now downloads its pinned FFmpeg from a byte-identical mirror; the bundled FFmpeg bytes, hash and notices are unchanged. Checkpoint, translation and browser-recovery fixes from v0.1.19, full-workspace AI comparison from v0.1.18 and contextual proofreading from v0.1.17 remain available. Whistle remains the default; no-telemetry controls, streaming and fonts 0.1.6 are unchanged.
For actual installer acceptance, immutable candidate identity, checksums and matching sources, see the versioned [WINDOWS-README.md](https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/WINDOWS-README.md), [WINDOWS-SHA256SUMS](https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/WINDOWS-SHA256SUMS) and [release assets](https://github.com/scottconverse/textflowkit/releases/tag/v0.1.20). The v0.1.19 receipt above is historical evidence only.

The v0.1.13 release fixes reproduced Whistle speech omissions with a 15-second
decode ceiling, anchored gap checks, and shared-context reconciliation, and it
records progress schema 2, so old 26-second-core partial jobs must restart. The
native Windows installer accompanies it with matching FFmpeg sources and notices.
The local browser
interface introduced in v0.1.10 remains in the core package, and
the v0.1.9 engine change (Whistle default, `openai-whisper` opt-in) is unchanged.
The local browser interface's own verification boundary is in
[section 7](#7-local-browser-interface); Whistle's is in
[section 8](#8-whistle-the-default-engine). Release artifacts and workflow
results are the publication evidence. The paragraphs below retain historical
evidence for v0.1.9, v0.1.8, v0.1.7, v0.1.6 and v0.1.5; they do not establish
v0.1.13 installed-package or harness verification.

The v0.1.9 release made Whistle the default engine and moved `openai-whisper` to
the optional `whisper` extra. Its own evidence is the local 4-hour CPU run and the
two-process durable-resume run recorded in
[section 8](#8-whistle-the-default-engine); that is first local test evidence, not
an installed-package or harness receipt.

The v0.1.8 release carried the four audit-lite fixes for the 2026-10-01
post-release audit, and the preceding v0.1.7 source-candidate verification
covered real CLI/HTTP/MCP speech, exports and completed resume. The v0.1.8
runtime fixes were independently checked through fresh-process CLI restart
probes, real SQLite setup-failure tests, and the full Windows test suite.

The v0.1.6 release passed the Windows/Linux/macOS CI matrix on the tagged
commit, and a fresh Windows Python 3.12 install of
`textflowkit[export,mcp,http]==0.1.6` from PyPI ran `doctor`, `selftest`, and a
tiny CPU transcription to JSON and PDF. Its published wheel and source archive
digests match the GitHub release assets. A local native-Windows YouTube run on
that commit returned 3 timestamped segments and a whole-word `elephants` match;
one clip is not evidence for the other recognized platforms or for accuracy in
general. The core `export` extra accepts `textflowkit-fonts` `>=0.1.5,<0.2`, so a
resolver is not required to select the 0.1.6 font release over an earlier
compatible one, though 0.1.5 and 0.1.6 are both published.

The v0.1.5 release passed Windows/Linux/macOS CI, a local native-Windows
YouTube smoke on the release commit, and a clean PyPI install with real
transcription and PDF output. Those checks do not establish live access to
every supported website, every AI harness, or every GPU configuration.

**PyPI description erratum:** the immutable v0.1.5 long description was built
from an earlier README and still says “v0.1.4 release” in its status paragraph.
The uploaded wheel and source archive are version 0.1.5; their hashes match
the GitHub v0.1.5 release. The current GitHub README and this manual correct
the wording. PyPI's already-uploaded release metadata cannot be rewritten in
place; a future package version will carry the corrected description.

## Optional local AI transcript cleanup (introduced in v0.1.12)

In v0.1.20, select **Side-by-side AI comparison** for full-workspace reading with
equal **Original** / **AI-cleaned** columns. Narrow screens stack the two with visible
labels. Use **Back to results**, **Escape**, or **Original only** to exit; switching
jobs resets the view and focus. Timestamps, uncertainty highlights/reasons and
**Copy corrected text** / **Save corrected TXT** remain available.

v0.1.12 adds **opt-in proofreading in the local browser UI only** (introduced in v0.1.12; unchanged in v0.1.13). After a transcription finishes, choose an
installed local Ollama model and click **Proofread with local AI**. Cleanup never
runs automatically. Ollama and cleanup models are not bundled in the installer.
The optional default preference is `qwen3.5:9b` only if already installed; its
size/performance fit has not been verified. Otherwise choose an installed local
model explicitly, such as `qwen3.8:27b-q4_K_M`. Larger models are never silently
selected. Install a model yourself through Ollama when needed; TextFlowKit does
not pull models, enable cloud tags, or use a paid provider.

The original transcript, job JSON, original copy button, search, and all existing
exports remain unchanged. Choose **Original only** or **Side-by-side AI comparison** in timestamp-anchored rows. Use **Copy corrected
text** or **Save corrected TXT** for the separate AI variant. The comparison
proofreads original source speech, not an optional translation. AI can make
plausible but wrong corrections, including names and facts: review against the
original and audio before using it. Prompt instructions reduce errors but do not
guarantee accuracy or resistance to instructions embedded in speech.

**Contextual proofreading introduced in v0.1.17:** clear ASR mistakes are corrected using
surrounding sentences; unclear words, names, garbled phrases and facts should be
flagged instead of guessed. Flagged source wording must remain verbatim even when
neighboring context is corrected. The comparison highlights those spans on both
sides and lists review reasons. Corrected TXT and clipboard include inline
`[REVIEW: reason]` markers after each flagged span. Hidden segments stay excluded
from comparison/copy/export. Empty flag lists mean the model reported none, not
that the text is verified. Older saved variants remain readable/exportable and
are labelled as not assessed for uncertainty; they are not silently reprocessed.

The model supplies exact source text and a bounded reason, with a 1-based
occurrence number only for repeated text. Python derives source/corrected offsets
(zero-based Unicode code points, exclusive ends); the model does no offset
arithmetic. Absent or ambiguous source spans, overlaps, invalid reasons and missing
metadata reject the whole attempt. If the model flags source wording but also
rewrites it, deterministic token-level comparison suppresses the entire overlapping
edit and retains the exact original region; separate nonoverlapping corrections
survive. Insertions at protected boundaries and adjacent whitespace/punctuation are
suppressed too. If a span cannot be mapped precisely through the copied regions,
the segment falls back to its original text with flags, without another model call. At most 20 spans per
segment, each 1–200 characters, are accepted. Stored offsets are revalidated
against the original on retrieval. A failed retry retains an earlier valid variant.
These checks protect reported spans, but cannot guarantee that the model detects
every ambiguity or avoids an unflagged hallucination. Check the audio before use.

Corrected segments retain source start/end timestamps and stable zero-based
original segment indices. They have no inherited word alignment or translation;
**corrected word timing is not verified**. A separate persisted variant records
local provider, requested/returned model, UTC completion time, endpoint, successful
`done_reason=stop`, policy version and original SHA-256. If original job JSON
changes, its correction is invalidated. No partial replacement is published: bad,
truncated, missing, duplicated, reordered or extra segments fail the entire attempt.
A failed retry retains an earlier fully validated variant only if its original
hash still matches.

Cleanup uses a separate SQLite file named `<job database filename>.cleanup.sqlite3`
beside `TEXTFLOWKIT_DB` (or the UI default database). Include it when backing up UI
data; it contains transcript text and provenance. The canonical job store is never
updated by cleanup. Reloading/reopening a completed job retrieves its saved variant,
even if Ollama is offline. Model selection is per attempt; it is not a global
transcription/translation model setting.

Configuration is process-local environment, consistent with the existing UI:

- `TEXTFLOWKIT_CLEANUP_OLLAMA_URL`: default `http://127.0.0.1:11434`; only HTTP on
  a literal loopback IP and explicit port is accepted (IPv6 `[::1]` also works).
  DNS names, credentials, other paths, remote hosts and redirects are refused;
  proxy environment variables are ignored by the cleanup client.
- `TEXTFLOWKIT_CLEANUP_MODEL`: optional preferred installed local tag; defaults
  to `qwen3.5:9b`. If absent from installed tags, explicit selection is required.
  Cloud tags and Ollama remote-model metadata are refused.

One cleanup runs at a time; the browser polls a background worker and remains
usable. Limits: 2,000 segments, 120,000 source characters, 60 chunks, at most
1,000 UTF-8 encoded bytes per chunk and 40 segments per chunk. Read-only neighboring
segments supply up to 6,000 additional source characters from the bounded passage,
helping resolve cross-segment sentences without merging them.
Each chunk uses one local inference; no automatic AI review pass is added.
Generation requests use temperature 0, thinking disabled, context 8,192 and at
most 4,096 generated tokens per chunk. Requests have a 180-second socket timeout,
bounded response reads (1 MiB), and strict 64 KiB model JSON limits. The overall
work budget remains 600 seconds, checked between requests and reads; a blocking
socket operation can take up to its remaining request timeout before failure is
observed. Oversize or timeout failures leave the original available.

Normal UI shutdown drains an active cleanup (it can take several minutes); there
is no cleanup cancellation button. Abrupt process exit leaves no partial variant;
an interrupted running lease becomes retryable after at most 785 seconds from its
start. Cleanup does not restart Ollama or stop/unload other models. Model text is
rendered with DOM text nodes, never HTML. Cleanup adds no Python dependency,
telemetry, cloud provider or network destination beyond the configured local
Ollama service. Existing media acquisition/translation network behavior is separate.

### Historical cleanup validation (2026-10-16)

The first cold full-UI attempt ended with a generic error and produced no variant;
the original remained intact. A subsequent hot 39-segment run returned zero text
edits despite clear source spelling errors, so it was not useful cleanup-quality
evidence. The final cold run began with the model explicitly unloaded and
completed all 39 segments in three chunks at
2026-10-16 17:39:52 UTC. It used matching requested/returned
`qwen3.8:27b-q4_K_M` and changed four segments. The original SQLite JSON matched
the source file, with segment IDs and timestamps preserved. The in-app-browser
side-by-side comparison was visible, and **Save corrected TXT** produced a
2,516-byte file whose SHA-256 matched the validated variant.

Observed edits included “guardrails,” “precludes,” and punctuation. “Fundamental”
and “victims” were plausible guesses, not verified against the audio. This is
measured evidence that the local full workflow completed and saved its separate
variant for this run; it does not establish transcription accuracy or general
cleanup quality. Review every correction against the audio. This is local workflow evidence,
not an audio-accuracy certification.
