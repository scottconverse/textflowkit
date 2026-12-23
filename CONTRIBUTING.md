# Contributing to textflowkit

Thanks for considering a contribution. This project is small and the bar is
simple: **don't let a claim outrun its evidence.**

## Setup

Requires **Python ≥ 3.10** and **ffmpeg** on `PATH`.

```bash
git clone https://github.com/scottconverse/textflowkit
cd textflowkit
python -m venv .venv
# Windows: .venv\Scripts\activate
# POSIX:   source .venv/bin/activate
pip install ./packages/textflowkit-fonts  # local optional PDF font companion
pip install -e ".[dev,mcp,http,streaming,export,whisper]"
```

The full suite needs both `streaming` (WebSocket transport) and `whisper`
(optional standalone engine) dependencies. Use a development environment; for
an existing AMD ROCm torch stack, follow [the install guide](docs/install.md)
to preserve that stack. Native live streaming supports Windows x86_64 only;
ordinary standalone platform support and defaults remain unchanged.

## Test and lint — the commands CI runs

```bash
ruff check .        # must pass with zero findings
python -m pytest    # full suite
```

Both run on pull requests and pushes to `main` via
[`.github/workflows/ci.yml`](.github/workflows/ci.yml). If you can run those two
commands clean, the lint and test stages should pass; the installed-wheel smoke
and runner setup are separate CI checks.

The live YouTube check is **not** a deterministic PR test. Maintainers run it
on a Windows machine before release using [the release checklist](docs/release-checklist.md)
and keep its JSON receipt. GitHub-hosted runners received YouTube's bot challenge,
so a red hosted-network attempt must not be represented as a product regression
or turned into a green release claim.

The test job runs a **3 OS x 4 Python matrix**: `ubuntu-latest`,
`windows-latest`, and `macos-latest`, each against Python 3.10, 3.11, 3.12, and
3.13 (12 jobs, plus lint).

- **Windows is the primary target** (native, ROCm, no WSL) — it must pass.
- **Linux and macOS** prove the code is not accidentally Windows-shaped.

Test on the oldest Python you can if you touch typing or `__future__` imports,
and be wary of anything time- or path-shaped: a wall-clock ordering bug once
passed on Linux and Python 3.13 while failing on Windows Python 3.10-3.12.

## Working on Whisper / GPU code

The default engine is Whistle (CPU-only, no PyTorch). The optional
`--engine whisper` uses `openai-whisper` on PyTorch. On AMD hardware that means a ROCm
build of torch; see [docs/install.md](docs/install.md) for the torch-pinning trap
(installing `openai-whisper` naively will replace a ROCm torch with a CPU wheel).

Most tests do **not** need a GPU or a model download. If you add one that does,
mark it so it can be skipped in CI.

## How the pieces fit together

[docs/architecture.md](docs/architecture.md) maps the core, CLI, MCP, and HTTP
doors, the single-owning-process job lifecycle (including startup recovery),
checkpoint reuse, and output publication. Read it before changing submission,
executor, runner, or checkpoint behaviour.

## Pull requests

- Keep the change scoped; state what it fixes.
- Add a test for a bug fix. If you cannot, say why in the PR description.
- Run `ruff check .` and `python -m pytest` before opening the PR.
- Do not commit media files, transcripts, or scratch output. `work/` is gitignored.
  The bundled `src/textflowkit/assets/selftest-speech.wav` is an intentional,
  small synthetic speech fixture; do not replace it with private recordings.

## Evidence language

This project was audited and the audit's rule applies to contributions too:

- "Read the file" ≠ "ran the product"
- "Tests exist" ≠ "tests prove the behavior"
- Prefer "I ran X and saw Y" over "should work."

A PR description that overstates what was verified will be sent back. That is the
whole point of the rule — see `docs/` and the repo's audit directive.

## Adding a media platform

Add its domains to `PLATFORMS` in `src/textflowkit/sources/detect.py`. If `yt-dlp`
already supports the site, that is usually the entire change — no pipeline or
renderer code is involved. Add a case to `tests/test_sources.py`.

Read [LEGAL.md](LEGAL.md) before adding a source adapter.

## Security

Do not open a public issue for a vulnerability. See [SECURITY.md](SECURITY.md).

## DeepSeek coding workers

When DeepSeek is selected for TextFlowKit coding, follow the required [isolated headless Codex workflow](docs/deepseek-worker.md): exact `deepseek-v4.1-flash:1214-cloud`, High effort (`model_reasoning_effort="high"`) for coding, Low for monitoring and routine checks, and Max for particularly difficult assignments. Do not use the historical Python agent loop or Claude Code. This does not change application engines or make DeepSeek the default for unrelated work.
