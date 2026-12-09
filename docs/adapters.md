# Developer and integration manual

**Privacy:** v0.1.20 retains the existing opt-outs for pyannote usage metrics and Hugging Face telemetry
before optional imports; necessary downloads, gated-model authentication and Whistle
as the default engine remain functional. Website analytics, RUM and NEL are disabled.
Older artifacts do not change automatically. See the [privacy policy](privacy.md)
for the exact controls and necessary functional network traffic.

Current release: [v0.1.20](https://github.com/scottconverse/textflowkit/releases/tag/v0.1.20).

v0.1.20 adds the optional Cohere Transcribe 2 engine and a byte-identical FFmpeg download mirror for the Windows installer build. For actual installer acceptance, immutable candidate identity, checksums and matching sources, see the versioned [WINDOWS-README.md](https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/WINDOWS-README.md), [WINDOWS-SHA256SUMS](https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/WINDOWS-SHA256SUMS) and [release assets](https://github.com/scottconverse/textflowkit/releases/tag/v0.1.20).

v0.1.20 adds an optional Cohere Transcribe 2 engine (`--engine cohere`) with word times, 14 languages and two pinned models, `cohere-transcribe-2.0` (default) and `cohere-transcribe-2.0-nano`. It needs the new `cohere` extra (torch, torchaudio and transformers 5.27.0 or later), is not part of `all` and is not bundled in the Windows installer. The Windows installer build now downloads its pinned FFmpeg from a byte-identical mirror; the bundled FFmpeg bytes, hash and notices are unchanged. Checkpoint, translation and browser-recovery fixes from v0.1.19, full-workspace AI comparison from v0.1.18 and contextual proofreading from v0.1.17 remain available. Whistle remains the default; no-telemetry controls, streaming and fonts 0.1.6 are unchanged. For actual installer acceptance, immutable candidate identity, checksums and matching sources, see the versioned [WINDOWS-README.md](https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/WINDOWS-README.md), [WINDOWS-SHA256SUMS](https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/WINDOWS-SHA256SUMS) and [release assets](https://github.com/scottconverse/textflowkit/releases/tag/v0.1.20).
For DeepSeek coding contributions, use the required [headless Codex worker workflow](deepseek-worker.md); this is a development tool, not a transcription-engine setting.

Start with the [user manual](user-manual.md) for everyday use. Harness versions
in the compatibility table below identify **historical test sessions**, not
the current TextFlowKit release or its installer acceptance.

textflowkit has one core and several thin doors. Nothing is duplicated between
them: the CLI, the MCP server, the HTTP API, and the local browser
interface (`textflowkit-ui`) all call `textflowkit.core.submission` and share one
job model for file and URL transcription. The optional live `StreamingSession`
API and WebSockets are ephemeral and bypass durable job submission.

![TextFlowKit shared-core architecture: five thin entry points feed one core. The CLI, Python API, MCP, HTTP API, and the local browser UI (a fifth door that mounts the existing HTTP app under /api and shares the same job store, adding transport only, not a new pipeline) sit above one core that acquires and decodes media, transcribes with the default Whistle engine or an explicitly selected openai-whisper/faster-whisper engine, keeps job state and resume checkpoints in an optional SQLite store, adds optional speaker or translation postprocessing, and publishes TXT, SRT, VTT, JSON, Markdown, and optional DOCX/PDF exports.](assets/architecture-overview.svg)

```
                    ┌──────────────────────┐
   CLI ────────────►│                      │
                    │   core              │
   MCP  ───────────►│   (pipeline + jobs) │
                    │                      │
   HTTP ───────────►└──────────────────────┘
```

## Windows desktop installer (v0.1.20)

[Download Windows x64 setup](https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/TextFlowKit-0.1.20-windows-x64-setup.exe) · [Matching sources and notices](https://github.com/scottconverse/textflowkit/releases/tag/v0.1.20)

**Historical v0.1.19 publication receipt.** The published v0.1.19 Windows installer was built from immutable tag v0.1.19 (commit `4c57e6e`) and the exact published core wheel. The publication receipt records actual EXE installation in an isolated directory, installed version 0.1.19, native Whistle timed-speech selftest, privacy guards, browser workspace launch (HTTP 200 and version 0.1.19) and installed browser comparison/navigation checks. That receipt describes acceptance at publication time; it does not attest to v0.1.20 or a later owner upgrade. Unchanged dependency source/notice snapshots retain their original v0.1.13 filenames and hashes. See the release [WINDOWS-README.md](https://github.com/scottconverse/textflowkit/releases/download/v0.1.19/WINDOWS-README.md) and [WINDOWS-SHA256SUMS](https://github.com/scottconverse/textflowkit/releases/download/v0.1.19/WINDOWS-SHA256SUMS) for the publication receipt and checksums.

The Windows x86_64 installer packages the existing browser interface for core v0.1.20 and must be built after tagged core publication. Its matching FFmpeg source and notice bundles must be distributed through the [v0.1.20 release](https://github.com/scottconverse/textflowkit/releases/tag/v0.1.20). Its bundle includes private embeddable CPython, the UI and HTTP, export, and streaming dependencies, the pinned Whistle model and runtime, and ffmpeg, ffprobe, and Node. It requires no separately installed Python, WSL, or Docker. The Python package remains supported for developers and integrations; Docker remains a separate operator deployment example.

The setup installs per user, adds a Start Menu entry, and offers an
optional desktop shortcut. Launching it will start the local server and open the
existing UI at localhost. Administrator rights are not normally required; the
installer is designed not to change global `PATH` or auto-update. The prebundled
Whistle assets and media binaries mean local file jobs need no first-use asset
download; URL media still needs network access. The default Whistle engine
supports only these seven advertised languages: `en`, `de`, `fr`, `es`, `it`,
`nl`, and `pl`.

UI data is designed to stay outside the install directory and be preserved on
upgrade and uninstall. Before either operation, stop the UI server with **Stop
server** and wait for it to exit. The installer will block while that server is
running rather than force-kill it; the stop action drains active jobs, so cancel a
job first if it should not finish. The installer does not bundle optional
`openai-whisper`, Cohere Transcribe 2 or diarization dependencies; those documented optional features
remain available to Python package users who install and configure the required
dependencies separately. Streaming dependencies are bundled, but streaming
remains opt-in, and physical browser microphone capture has not been verified.
The installer bundle includes third-party license and notice files,
including FFmpeg's LGPL notices and corresponding-source information. Matching dependency source snapshots and their checksums accompany this release. Starting with v0.1.20, the installer is Authenticode-signed by Scott Converse; Windows SmartScreen may still show a warning while a new release builds reputation.

```mermaid
flowchart LR
    Setup[Per-user Windows x86_64 installer] --> Runtime[Private embeddable CPython and bundled components]
    Shortcut[Start Menu or optional desktop shortcut] --> Server[Local server at 127.0.0.1]
    Runtime --> Server
    Server <--> Browser[Existing browser UI at localhost]
    Server --> Core[Existing HTTP adapter and shared TextFlowKit core]
    Core --> Data[Per-user jobs, uploads, transcripts, and outputs outside install folder]
```

This is a locally built and tested packaging path for the local UI; it does not turn the public
static website into a hosted transcription service or change the developer API
contracts.

## Resuming and batching

`textflowkit transcribe --resume` reuses completed work, and
`textflowkit batch` runs many sources in one invocation.

Resuming across process restarts needs a **durable job store**: set
`TEXTFLOWKIT_DB` to a SQLite file path. Batch can run ephemerally, but
`batch --resume` cannot recover past work without it.
Without it the store lives in the process, so no checkpoint can outlive the run
and `--resume` cannot find anything to reuse. The CLI says so on stderr rather
than silently re-transcribing - if you see that warning, set `TEXTFLOWKIT_DB`.

For local files, resume requires the source to still exist and match the saved
path, size, and SHA-256 digest as well as model/language/options. A changed or
missing local file produces an error; resubmit without resume to transcribe the
new content. Legacy local checkpoints without a digest are rejected for reuse.
URL resume reuses the saved transcript for the same URL/options but makes no
claim that the remote media bytes have remained unchanged.

## Harness transport support

**Evidence tier: historical live-connection.** DSH, Claude Code, and OpenCode's
own MCP clients connected on 2026-09-21; Codex desktop later made a successful
`list_jobs` call after its unrelated model-catalog repair. These checks are
stronger than reading config files, but are **not** end-to-end transcription
runs driven by each harness. Versions and behavior can change.

| Harness | Version | Transport used | How it was verified |
|---|---|---|---|
| **DSH** | 0.1.5-rc.2 | stdio | Profile composed with an `insert` patch and `failOnStartupError: true`; DSH's own MCP client spawned the server as a child, completed the handshake, discovered all **then-current 8 tools**, and a real `list_sources` call returned data. Resume/batch tools were added later and are not covered by this historical harness check. |
| **Claude Code** | 2.1.269 | stdio | `claude mcp add` + `claude mcp list` → `√ Connected` |
| **Codex desktop** | later check | stdio | After an unrelated model-catalog compatibility repair, a live textflowkit `list_jobs` call succeeded. The 2026-09-21 Codex CLI 0.147.0 attempt had failed before connection; that older failure is not a current textflowkit result. |
| **OpenCode** | 1.18.18 | Streamable HTTP | `opencode mcp add --url` + `opencode mcp list` → `✓ textflowkit connected`; `opencode mcp debug` → `HTTP response: 200 OK` |

Two transport notes learned from doing this:

- **OpenCode's tested `mcp add` path accepts only `--url`** — no command flag.
  The verified connection therefore used HTTP (`textflowkit-mcp --transport
  http`); this is not a claim that every OpenCode configuration forbids stdio.
- **Claude Code's `mcp add` cannot pass a bare `-m module` argument** in this
  version. Use the `textflowkit-mcp` console script instead — that form is
  verified connected above.

The negotiated MCP protocol version from a real stdio handshake on 2026-09-21 is
**2025-06-18** (asserted by `tests/test_stdio_protocol.py`, which records the
version the server actually reports rather than a remembered value).

### DSH configuration (stdio)

```yaml
- insert:
    - id: mcp-textflowkit
      name: '@deepseek-ai/dsh-mcp-client'
      config:
        serverName: textflowkit
        transport: stdio
        command: /path/to/textflowkit-mcp
```

`insert:` is required — a patch entry that is not wrapped in `insert` is treated as
targeting an existing entry and fails with `patch: entry "<id>" not found`.

## MCP (for AI harnesses)

```bash
python -m pip install "textflowkit[mcp] @ https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/textflowkit-0.1.20-py3-none-any.whl"
textflowkit-mcp                      # stdio (default)
textflowkit-mcp --transport http --host 127.0.0.1 --port 8766
```

Tools: `list_sources`, `transcribe_media`, `submit_batch_media`, `resume_job`,
`get_job_status`, `get_transcript`, `export_transcript`, `list_jobs`,
`cancel_job`, `search_transcript`.

Read-only tools carry `readOnlyHint: true`. Submission and export tools carry
`openWorldHint: true`; resume and cancellation are marked as mutating.

The MCP tools share the **core** options with the HTTP bodies above, but the
request *shapes* differ between surfaces - they are not interchangeable
payloads. The table below is the contract; a caller must not build one from an
HTTP batch item by hand.

| Option | HTTP single (`POST /jobs`) / batch item | MCP `transcribe_media` | MCP `submit_batch_media` |
|---|---|---|---|
| Input | `source: string`, required | `source: string`, required | `sources: list[string]`, required |
| `formats` | **list** of strings (e.g. `["json","srt"]`); default `json`,`srt`,`txt` | **comma-separated string** `"json,srt,txt"` | **comma-separated string** |
| `language`, `output_dir`, `model`, `device`, `engine`, `diarize`, `translate_to` | same fields on the single item; on HTTP batch each item carries its **own** copy, applied only to that item | same | shared across all sources |
| `cookies_from_browser` | accepted on the HTTP single `POST /jobs` and on each HTTP batch item | accepted | accepted (shared across all sources) |
| Resume | batch wrapper `resume: bool`; single `POST /jobs/{id}/resume` | `resume_job` tool | `resume: bool` |

The `cookies_from_browser` value is accepted on every surface. On `transcribe_media`
and `submit_batch_media` it is one shared value applied to each request the call
builds; on HTTP it is **per item**: each entry of `jobs` is a full
`TranscribeRequest`, so two items can name different models or languages. The MCP
batch tool instead takes its options **once** and applies them to every source.
Whichever surface supplies it, a cookie request is refused by the shared
production guard when `TEXTFLOWKIT_PROFILE=production` (see the production
settings reference below); it is honoured only in the developer/owner profile.

`output_dir` omitted writes no rendered files, but a durable transcript is still
kept: with `TEXTFLOWKIT_DB` set the transcript survives the process, so "no
output files" is not "memory only."

On `transcribe_media` an unknown engine name or a missing optional package comes
back as `{"error": ...}` before any job is queued. On `submit_batch_media` each
source is admitted independently, so such a refusal is that source's error in
the returned `jobs` list - carrying its zero-based `index` and best-effort
`source` - and the other sources are still queued, reported in submitted order.
The MCP batch tool takes engine (and every other option) **once** for the whole
call, so an unusable engine is not a per-source refusal: it means every item
carries an admission error. The response `count` and each item's
`state`/`error` describe **admission**, not completion: a queued item still has
to be polled to a terminal state.

**`sources` entries are expected to be strings.** The tool's schema types the
argument as `list[Any]`, not `list[str]`, precisely so that a *bad entry* is that
entry's own item error rather than a whole-call schema rejection: an entry that
is not a string - a nested object, a number, or any other non-string value - is
raised as a `TypeError` inside the per-item boundary and reported at its `index`
while the remaining entries are still queued. A string is valid whether or not
it is empty-but-shaped like a source; the error is *non-string*, not
*non-object*. So the parameter is typed permissively but the contract is "one
string per source" - pass `["https://...", "C:\\media\\clip.mp4"]`, not nested
objects or numbers. A malformed entry is not a reason the whole batch fails.

### Harness configuration

DSH (`cordis.yml` patch), HTTP example (**not live-connection verified**):

```yaml
- insert:
    - id: mcp-textflowkit
      name: '@deepseek-ai/dsh-mcp-client'
      config:
        serverName: textflowkit
        transport: streamable-http
        url: http://127.0.0.1:8766/mcp
```

For verified DSH stdio configuration, use the `insert:` patch above and point
`command` at the installed `textflowkit-mcp` executable.

Claude Code:

```bash
claude mcp add textflowkit -- textflowkit-mcp
claude mcp add --transport http textflowkit http://127.0.0.1:8766/mcp
```

OpenCode (`opencode.json`):

```json
{ "mcp": { "textflowkit": { "type": "remote", "url": "http://127.0.0.1:8766/mcp" } } }
```

## HTTP (for software products and web frontends)

```bash
python -m pip install "textflowkit[http] @ https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/textflowkit-0.1.20-py3-none-any.whl"
textflowkit-http --host 127.0.0.1 --port 8767
```

| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | liveness |
| GET | `/sources` | platforms, formats |
| POST | `/jobs` | submit a job (202 + job id) |
| POST | `/jobs/batch` | submit independent jobs (`{"jobs":[...],"resume":true}`) |
| POST | `/jobs/{id}/resume` | resume a saved durable request/checkpoint |
| GET | `/jobs` | list recent jobs |
| GET | `/jobs/{id}` | job status |
| GET | `/jobs/{id}/transcript?format=&offset=&limit=&start=&end=&include_words=` | rendered transcript, optionally sliced; word timings are opt-in for JSON |
| GET | `/jobs/{id}/search?q=&limit=&context=` | search a transcript |
| POST | `/jobs/{id}/export?formats=docx&formats=pdf` | write files to disk (docx/pdf included) |
| POST | `/jobs/{id}/cancel` | request cancellation |

Both submission bodies (`POST /jobs` and each item of `POST /jobs/batch`) accept
the same options: `source`, `language`, `formats`, `output_dir`, `model`,
`device`, `engine`, `cookies_from_browser`, `diarize`, and `translate_to`. On
`/jobs/batch` these are **per item**: each entry is its own full request, so an
item's model/language/device apply only to that item (unlike the MCP batch tool,
which takes one shared set for every source).
`engine` defaults to `whistle` (a CPU-only native CLI needing no torch).
`engine: "whisper"`
selects openai-whisper on the torch stack — ROCm on AMD, CUDA on NVIDIA, CPU
otherwise — and needs `pip install "textflowkit[whisper] @ https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/textflowkit-0.1.20-py3-none-any.whl"`; `engine:
"faster-whisper"` is the opt-in CTranslate2 engine for CPU and Apple Silicon that
needs `pip install "textflowkit[faster-whisper] @ https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/textflowkit-0.1.20-py3-none-any.whl"`; `engine: "cohere"` is the
opt-in Cohere Transcribe 2 engine that needs the `cohere` extra (see
[install notes](install.md#optional-engine-cohere-transcribe-2)). An unknown engine name, an
unsupported language or non-CPU device for Whistle, or a missing extra is refused
rather than silently re-routed, and no speed or accuracy comparison between the
engines is claimed. On a **single**
submission (`POST /jobs`) an unknown engine name or a missing extra is answered
with **422 before a job record is written**. On `/jobs/batch` each item is
admitted independently: an unusable engine (or any other per-item refusal - an
unsupported format, an empty source) is reported as that item's error, in place,
carrying its zero-based `index` and best-effort `source`, and the other items are
still queued and reported in the submitted order. The envelope shape is the
whole-request case: a batch body that fails `BatchRequest` — most obviously a
`jobs` value that is not a list at all, but also a request body that does not
decode to that model (a missing or non-object top-level body, or an invalid
`resume`) — is a whole-request 422. An
individual entry that is not an object (or carries a malformed field) is that
entry's item error, never a whole-request refusal. The choice is stored on the
durable request and checked again when the job is resumed - except for a job that
already finished, which is answered from its stored transcript and needs no
engine. A resume refused for an unusable engine leaves the job's terminal state,
error, and cancellation flag untouched, so nothing is left queued-less in
`pending`.

**202 means admitted, not completed.** Both `POST /jobs` and `POST /jobs/batch`
return a job handle as soon as work is queued; the response does not mean the
transcription succeeded. `/jobs/batch` returns `{count, jobs}` where each entry
carries its `index`, `source`, and either a `job_id`/`state` or an `error`, and
the entry count always matches the number of submitted items. Poll each returned
job to a terminal state (`done`, `error`, or `cancelled`) before treating it as
finished. A missing or unusable **engine** is a per-item error on the batch route
(HTTP 422 on the single route); a batch body that fails the envelope model — a
`jobs` value that is not a list, or a body missing its required shape — is the
whole-request 422 case.

### Developer mode and production profile

Developer mode is localhost-only by default and has no authentication. Binding
to a reachable interface is **refused at startup** unless explicitly enabled:

```bash
textflowkit-http --host 0.0.0.0
# error: refusing to bind to '0.0.0.0': the HTTP surface has no authentication ...
```

Loopback (`127.0.0.1`, `localhost`, `::1`) is always allowed. To bind elsewhere
you must say so explicitly:

```bash
textflowkit-http --host 0.0.0.0 --allow-remote
TEXTFLOWKIT_ALLOW_REMOTE=1 textflowkit-mcp --transport http --host 0.0.0.0
```

The same policy is enforced per request, so it also covers the JSON HTTP app
started directly through an ASGI server (`uvicorn
textflowkit.adapters.http_server:app`), where the startup check above never
runs. The MCP Streamable-HTTP app carries the same per-request boundary, for
the same reason: the MCP SDK's DNS-rebinding protection checks `Host` and
`Origin` but never the client's address, so an app built with
`mcp.streamable_http_app()` and reached through another ASGI server would accept
a remote caller that sends a loopback `Host`. `run_http()` performs the startup
bind check itself, so calling it from Python refuses a wide bind exactly as the
CLI does.
A developer-mode request is refused with `403` unless its `Host` header
names loopback, any `Origin` header it carries names a loopback origin, and the
client's own address (not `X-Forwarded-*`, which is not trusted) is loopback.
That blocks a hostname that resolves to loopback (DNS rebinding) and cross-site
browser requests. The peer test is fail-closed: a request whose peer the server
does not report as an IP address - including one that reports no peer at all,
as an in-process ASGI test harness does - is refused rather than assumed local,
because headers a browser sends cannot stand in for the caller's address.
`--allow-remote` / `TEXTFLOWKIT_ALLOW_REMOTE=1` is the single opt-in for all
three: behind a gateway the public `Host` arrives, so this allowlist cannot
apply.

Do not expose developer mode to untrusted callers. For the JSON HTTP adapter,
`TEXTFLOWKIT_PROFILE=production` fails closed unless a Bearer API token, explicit
input/output/work roots, and an on-disk SQLite job store are configured. It
enforces a bounded request body, per-process rate limit, pending queue, media
size, source duration, rendered-output size, and transcript page size. Known
oversize downloads are refused before transfer; download progress is capped
during transfer. A bounded ffprobe rejects known overlong sources before full
decode; the production profile adds decoded-byte and duration caps even when
metadata is missing. Each job gets its own scratch directory under
`TEXTFLOWKIT_WORK_ROOT`.

One decode limit is **not** production-only. ffmpeg decoding runs under a
wall-clock timeout in every profile, so a local `textflowkit transcribe`/`batch`
run, a stdio MCP server, and the JSON HTTP adapter all stop a decode that
exceeds it and report the setting to raise. The default is 600 seconds; set
`TEXTFLOWKIT_FFMPEG_TIMEOUT_SECONDS` (seconds) before starting the process to
allow a longer decode. This is separate from the production-only caps above,
which apply only while `TEXTFLOWKIT_PROFILE=production`.

```bash
export TEXTFLOWKIT_PROFILE=production
export TEXTFLOWKIT_API_TOKEN='replace-with-a-long-random-secret'
export TEXTFLOWKIT_INPUT_ROOT=/srv/textflowkit/input
export TEXTFLOWKIT_OUTPUT_ROOT=/srv/textflowkit/output
export TEXTFLOWKIT_WORK_ROOT=/srv/textflowkit/work
export TEXTFLOWKIT_DB=/srv/textflowkit/jobs.db
export TEXTFLOWKIT_EGRESS_PROXY=http://127.0.0.1:8888 # SSRF-filtering proxy, required for URL input
textflowkit-http --host 127.0.0.1 --port 8767
```

Send `Authorization: Bearer <token>` on every request. For remote clients,
terminate TLS and enforce independent rate/egress policy at a trusted gateway;
the built-in limiter is per process, not a distributed quota. A proxy is not
bundled: production URL jobs fail if `TEXTFLOWKIT_EGRESS_PROXY` is unset, and
the operator must ensure that proxy blocks private/loopback destinations and
DNS rebinding. External JavaScript runtimes are disabled for production URL
jobs because they are not guaranteed to honor yt-dlp's proxy; this may limit
some YouTube formats. Local-file jobs do not require network egress. Streamable-HTTP
MCP is a separate surface: it enforces the loopback peer/`Host`/`Origin`
boundary described above and stands it down on `--allow-remote` /
`TEXTFLOWKIT_ALLOW_REMOTE=1`, and should remain on loopback or behind a gateway;
the JSON HTTP production token does not automatically secure it.

**Browser cookies are refused in the production profile.** `core.service`
rejects any submission carrying `cookies_from_browser` while
`TEXTFLOWKIT_PROFILE=production`, before a job record is written. This applies to
**every** surface that reaches the shared submission contract - a single or
batch HTTP submission, an MCP submission, a CLI run, and the **resume** of a
request saved earlier with the option - because the server cannot tell an
owner-run CLI from a remote caller. Keep cookie-assisted jobs in the deliberate
owner developer profile.

#### Production settings reference

Every numeric limit below is read by `core.service` at request time and must be a
positive integer; a bad value fails the request closed rather than being ignored.
The **five** "required" settings - `TEXTFLOWKIT_API_TOKEN`, `TEXTFLOWKIT_INPUT_ROOT`,
`TEXTFLOWKIT_OUTPUT_ROOT`, `TEXTFLOWKIT_WORK_ROOT`, and `TEXTFLOWKIT_DB` - must be
present (see the checks in `validate_production_config`) or the profile refuses to
serve at all.

| Environment variable | Default / requirement | Applies to |
|---|---|---|
| `TEXTFLOWKIT_PROFILE` | `developer`; set to `production` explicitly | Shared profile checks; JSON HTTP auth middleware |
| `TEXTFLOWKIT_API_TOKEN` | **required**, ≥ 16 characters | JSON HTTP, every request including `/health` |
| `TEXTFLOWKIT_INPUT_ROOT` | **required**, must be an existing directory | Local-input boundary |
| `TEXTFLOWKIT_OUTPUT_ROOT` | **required**, created if absent | Rendered-output boundary |
| `TEXTFLOWKIT_WORK_ROOT` | **required**, created if absent | Per-job scratch directory |
| `TEXTFLOWKIT_DB` | **required**, on-disk SQLite (not `:memory:`) | Durable jobs; one owning process |
| `TEXTFLOWKIT_MAX_REQUEST_BYTES` | 65,536 bytes (64 KiB) | Request body cap |
| `TEXTFLOWKIT_RATE_PER_MINUTE` | 60 per client per process | Per-process rate limit, not a distributed quota |
| `TEXTFLOWKIT_MAX_DURATION_SECONDS` | 14,400 s (4 hours) | Source and decoded duration |
| `TEXTFLOWKIT_MAX_OUTPUT_BYTES` | 52,428,800 bytes (50 MiB) | Rendered output and read response |
| `TEXTFLOWKIT_MAX_MEDIA_BYTES` | 1,073,741,824 bytes (1 GiB) | Download, media, and decoded-audio size |
| `TEXTFLOWKIT_MAX_PENDING_JOBS` | 100 | Executor pending queue capacity |
| `TEXTFLOWKIT_MAX_CONCURRENCY` | 1 | Executor worker count |
| `TEXTFLOWKIT_EGRESS_PROXY` | **required for URL input**; absent means URL jobs fail closed | Operator SSRF-filtering egress |
| `TEXTFLOWKIT_TRUSTED_PROXY_IPS` | unset = the TCP peer is the identity | Comma-separated IPs/CIDRs; a malformed value fails closed (503) |
| `TEXTFLOWKIT_FFMPEG_TIMEOUT_SECONDS` | 600 s | Decode wall-clock; **all profiles**, not production-only |

Two production read caps are numeric but are not environment variables: HTTP
transcript paging defaults to `limit=100` and rejects `limit > 500` (HTTP 422),
and HTTP search caps `limit` at 500 and `context` at 20. These are HTTP checks;
MCP is a separate surface and does not share this token or these caps.

### Container example (Dockerfile and Compose)

The repository root carries a `Dockerfile` and a `compose.yaml` that run this
production profile as a nonroot process. They are a **Linux deployment surface**,
not part of a local install, and they are an example rather than a deployment:
they build a server, not a published service.

```bash
cp .env.example .env         # then put a long random token in it
mkdir -p data/input          # media the container is allowed to read
docker compose up --build -d
docker compose ps            # `healthy` is the container's own authenticated probe
```

`docker compose ps` reports the **container's health status**, which is the probe
in `healthcheck.test` calling `/health` with the Bearer token from the container's
own environment. It is not a call from your host. To run that same probe on demand,
use `docker compose exec`: it reads the token inside the container, so no token
value reaches any command line, and it fails the same way the healthcheck would -
it asserts on the response body rather than printing it:

```bash
docker compose exec textflowkit-http python -c "import os, urllib.request; request = urllib.request.Request('http://127.0.0.1:8767/health', headers={'Authorization': 'Bearer ' + os.environ['TEXTFLOWKIT_API_TOKEN']}); body = urllib.request.urlopen(request, timeout=3).read(); assert b'status' in body, body"
```

A host `curl` is deliberately not shown. `docker compose` reads `.env` to
interpolate the Compose file; it does not export those values into your shell, so
a host request would send an empty bearer token. Exporting the variable to make
the call work would put the token value in that client's argv, which is what the
token note below keeps out of command lines.

The image carries ffmpeg and a JavaScript runtime, installs the package with the
`http` extra, and runs `textflowkit-http --host 0.0.0.0 --allow-remote` as uid
10001. The host port is published to `127.0.0.1` only. The token comes from the
operator's environment (`${TEXTFLOWKIT_API_TOKEN:?...}`), and the server refuses
to start without one; nothing in the repository carries a working token.

That is one shared token in an environment variable, and it is **not**
secret-store isolation. It stays out of the command line, so `ps` cannot show it,
but Docker records the value in the container's configuration, where
`docker inspect` and `docker compose config` render it to anyone who can reach
the daemon, and `/proc/<pid>/environ` exposes it inside the container to anything
running as the same user. `.env` is ignored by git, not encrypted. Restrict
access to the daemon, the Compose file, and the env file, and treat a stronger
secret store as a separate decision rather than something this example provides.

Four things the example deliberately does not claim to solve:

- **No TLS, no gateway, no independent rate or quota policy.** Put a trusted
  gateway in front of it. The built-in limiter is per process.
- **No SSRF-filtering egress proxy is bundled**, so `TEXTFLOWKIT_EGRESS_PROXY` is
  left unset and production **URL jobs fail closed**. Local files and `/health`
  work; supply a proxy that blocks private/loopback destinations and DNS
  rebinding to serve URLs. See "Developer mode and production profile" above.
- **One process.** `replicas` is pinned to 1 and `TEXTFLOWKIT_MAX_CONCURRENCY` to
  its default of 1, because the durable SQLite store has one owning process. Do
  not scale it out.
- **No website.** Nothing here serves a public page, and the host binding keeps
  the port off every interface.

The JavaScript runtime in the image is Node 22 or newer, because the installed
yt-dlp refuses anything below 22 (`yt_dlp/utils/_jsruntime.py`). Note that the
production URL path does not use it: external JS runtimes are disabled there so
they cannot bypass the egress proxy. It is present for the developer profile and
for what `doctor` reports. The build fails rather than shipping a runtime below
the floor.

**Verification limit.** The container itself has **not** been built, started, or
health-checked anywhere: no container engine was installed on the machine this
example was written on. What is covered are static contract checks
(`tests/test_container_example.py`) over both files - package set, the nonroot
user and its directory ownership, the remote opt-in, the authenticated
healthcheck, the production settings, the loopback-only host port, persisted
roots, and the absent proxy - plus a native run of the production profile's
`/health` with and without its token, which is not a container run. No `docker
build` or `docker compose up` is claimed to have run: this is a source example,
not a verified image.

### Client identity behind a proxy

The production rate limit is per client. Behind a reverse proxy every request
arrives from the proxy's address, so without configuration one bucket serves
every caller. Name the proxy, and each forwarded client gets its own bucket:

```bash
export TEXTFLOWKIT_TRUSTED_PROXY_IPS=127.0.0.1            # one proxy
export TEXTFLOWKIT_TRUSTED_PROXY_IPS=10.0.0.0/8,2001:db8::1  # a network, IPv4 or IPv6
```

Comma-separated IP literals and CIDR networks. A value that is not an address or
network - a hostname, a blank entry, `*` - makes the service refuse requests with
`503` rather than be ignored, because an operator who believes a proxy is trusted
when it is not would never see the mistake.

Two rules keep this from becoming a spoofing hole:

- **Only a configured proxy is believed.** If the TCP peer is not in the list,
  every `X-Forwarded-For` value is ignored and the peer itself is the identity.
  A direct client cannot name itself.
- **The rightmost untrusted hop wins.** A proxy appends the address it saw to the
  *right* of the header; everything left of that was typed by the caller. So
  `X-Forwarded-For: 1.2.3.4, 198.51.100.7` from a trusted proxy counts against
  `198.51.100.7` no matter what `1.2.3.4` claims. Several `X-Forwarded-For`
  header lines are joined before the walk, so a proxy that appends its own line
  rather than extending the caller's value is handled the same way.
  Unparseable text is never adopted as an identity; it falls back to the proxy's
  own address.

This rule assumes the trusted proxy *adds* the address it saw rather than
forwarding whatever the caller sent (nginx's `$proxy_add_x_forwarded_for`, for
instance). A proxy that passes a client-supplied `X-Forwarded-For` through
unchanged hands that client the choice of its own identity, and no header
inspection can detect the difference.

With `TEXTFLOWKIT_TRUSTED_PROXY_IPS` unset, behaviour is unchanged: the peer
address and nothing else.

**Started through `textflowkit-http`, this is the whole story.** The CLI disables
uvicorn's own proxy-header middleware. Not because that middleware reads the
chain wrongly - its normal path walks it from the right too - but because it
applies a *second* trust set of its own (`127.0.0.1` and `::1` by default, or
`FORWARDED_ALLOW_IPS`) and can rewrite the peer before this app sees it. With it
off, the peer is the raw TCP peer and `TEXTFLOWKIT_TRUSTED_PROXY_IPS` is the only
trust configuration in play. If you start the ASGI app directly instead, the same
switch is yours:

```bash
uvicorn textflowkit.adapters.http_server:app --no-proxy-headers
```

Leaving that middleware on (`--proxy-headers`) means its trust set, not this
setting, decides the peer. Two of its cases differ from the rule above and are
worth knowing: configured to trust everything (`--forwarded-allow-ips=*`) it
returns the leftmost entry unconditionally, which the caller can type; and when
every hop in the chain is already trusted it falls back to the leftmost entry
too, where this implementation falls back to the peer. Everywhere else the two
agree. So if you do leave it on, put it behind a proxy that appends its own
observation rather than forwarding the caller's header, and keep
`FORWARDED_ALLOW_IPS` narrow.

## Live microphone streaming (`/stream`, opt-in)

In v0.1.20, native live streaming (introduced in v0.1.11) supports **Windows x86_64 only**. Other live
platforms are unsupported; existing standalone defaults and platform support are
unchanged. Physical browser microphone capture was not verified. The public site
is static documentation and serves no streams. Both local server surfaces can
carry a live microphone stream when
`TEXTFLOWKIT_STREAMING=1` is set: the developer HTTP app at `/stream`, and the UI at
`/api/stream`. It is **off by default** - with the switch unset the route does not
exist and a connection is refused before any session is allocated - and it needs the
`streaming` extra (`websockets`).

```powershell
python -m pip install "textflowkit[streaming] @ https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/textflowkit-0.1.20-py3-none-any.whl"
# Native Windows PowerShell:
$env:TEXTFLOWKIT_API_TOKEN="choose-a-long-random-token"
$env:TEXTFLOWKIT_STREAMING="1"
textflowkit-http --streaming          # ws://127.0.0.1:8767/stream
# or the documented import target directly - the WS bounds are NOT automatic here,
# the plain uvicorn line above would keep uvicorn's larger defaults and deflate on:
uvicorn textflowkit.adapters.http_server:app --host 127.0.0.1 --port 8767 `
  --ws-max-size 32768 --ws-max-queue 5 --ws-per-message-deflate false --no-proxy-headers
```

The launcher (`textflowkit-http --streaming`) applies those bounds for you; a direct
ASGI invocation only has them when the flags are passed. `--no-proxy-headers` keeps
a proxy header from rewriting the peer address the loopback check reads (the same
switch the proxy-identity section above discusses).

The endpoint is a plain version-1 JSON + PCM WebSocket: one `start`, binary audio
(16 kHz mono s16le, ≤ 32000 bytes/frame), then `finish` or `cancel`; the server sends
`ready`, `event`s, and exactly one terminal `final` or `error`. Sessions are
ephemeral - no job row, no resume, no reconnect. Auth is fail-closed and there is no
anonymous path: a non-browser client sends `Authorization: Bearer` (or `token` in the
start JSON); a browser the UI served sends the UI capability. The standalone
`/stream` may additionally admit exact extra origins from
`TEXTFLOWKIT_STREAMING_ORIGINS` (token-authenticated); the UI's own origin is never
widened by that list. Streaming is loopback-only even under
`TEXTFLOWKIT_ALLOW_REMOTE`. The full contract, lifecycle, limits, and a generic
integration recipe are in [streaming.md](streaming.md).

## Local browser interface (`textflowkit-ui`)

`textflowkit-ui` is a fourth thin door beside the CLI, MCP, and HTTP entry
points. It mounts the developer HTTP app (`adapters.http_server`) under `/api`
**unchanged** - the same routes, the same submission contract, the same job
store - and adds only transport: a loopback-only browser session layer, a
streamed upload, a fixed-format download, and a capability endpoint. It
**ships in the core package as of v0.1.10** (it needs the `http` extra, which
supplies FastAPI and uvicorn, and adds no new dependency). It has no public site
of its own: it is a local app, not a hosted service.

```bash
python -m pip install "textflowkit[http,export] @ https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/textflowkit-0.1.20-py3-none-any.whl"
textflowkit-ui                 # serve on 127.0.0.1 and open a browser
textflowkit-ui --no-browser --port 8901
```

![TextFlowKit local browser interface request flow: the operator opens the workspace from a desktop shortcut or the textflowkit-ui command, which launches a loopback-only server on 127.0.0.1 that holds an exclusive owner lock on the durable SQLite database; the operator drops a file or pastes a URL, a file is streamed to a per-user upload folder capped at 2 GiB by default; both become a submission through the same shared submission contract the CLI, MCP, and HTTP doors use, writing a durable job that runs through the shared core (Whistle by default or an explicit optional engine) decoding with ffmpeg and transcribing on this machine; a finished transcript is searchable, copyable, downloadable in a fixed format list, and playable with the browser's native player on the currently selected media.](assets/local-ui-flow.svg)

Because it is a browser door and not a product, its rules are **stricter** than
the developer HTTP app's:

- **Loopback only, always.** It binds `127.0.0.1` and refuses any non-loopback
  host, and it does **not** honour `TEXTFLOWKIT_ALLOW_REMOTE` - that opt-in widens
  the developer API, and an unauthenticated browser interface must not be
  reachable off the machine.
- **A session capability on every mutator.** The shell embeds a per-process
  random token in a `<meta>` element; every POST carries it in
  `x-textflowkit-ui-capability`. A request must also pass a loopback host, a
  provably-loopback peer, and an `Origin` that is *exactly* this UI's own origin.
  The token never appears in a URL, a cookie, or a log line.
- **No external asset, no telemetry.** The shell and its CSS/JS are served from
  the package; the page loads no CDN script and no analytics. (`/ui/capabilities`
  reports what the install can do without loading a model or downloading
  anything.) Network *is* used for a URL source, an engine's first-use model
  download, and a remote/cloud translation backend - see the translation caveat
  [above](#translation): a `:cloud` model or a remote `TEXTFLOWKIT_OLLAMA_HOST`
  sends transcript text to that host. Local media and a local translation model
  keep transcripts on the machine.

### One owner per database

The UI runs startup recovery and the worker pool, so a store is owned by one UI
process. It takes an **operating-system file lock** (`msvcrt` on Windows, `flock`
on POSIX) on a persistent sibling of the database, keyed by the *resolved* path,
*before* recovery runs. The kernel holds the lock for the live holder and releases
it on exit **or crash**, so a killed run never blocks the next launch. A second
launch discovers the running instance's loopback URL from a small record beside
the lock and opens that instead of starting a competing server. Ownership is
proved by the held lock plus a matching record - never by signalling or inspecting
a pid. The same rule as every door still applies: **do not point two processes at
one database file.** See the [architecture guide](architecture.md#one-owner-per-database).

### Uploads and downloads

A dropped file is streamed as the **raw request body** to a fresh, server-named
file under the per-user work directory (default cap 2 GiB,
`TEXTFLOWKIT_UI_MAX_UPLOAD_BYTES` overrides it); the size is capped both by the
declared length and while streaming, and a refused, aborted, or oversized upload
leaves no partial file. The staged path is generated by the server, never taken
from the request, and a `mode: "upload"` submission names only an `upload_id`
that is resolved back inside the uploads directory. Downloads come from a **fixed
format allowlist** (TXT, Markdown, SRT, VTT, JSON, DOCX, PDF) rendered through the
same `render` layer the other doors use; the filename is built from the job id,
never from caller input.

The UI adds **no new storage variable**: it fills in `TEXTFLOWKIT_DB`,
`TEXTFLOWKIT_WORK_ROOT`, and `TEXTFLOWKIT_OUTPUT_ROOT` with per-user defaults
(`%LOCALAPPDATA%\TextFlowKit\ui` on Windows) only when they are unset, so an
explicit environment override is honoured unchanged.

## Durable job state

By default jobs live in memory and are lost when the process exits. Set
`TEXTFLOWKIT_DB` to a file path and job state becomes durable:

```bash
TEXTFLOWKIT_DB=/var/lib/textflowkit/jobs.db textflowkit-mcp --transport http
```

Backed by SQLite (WAL). Transcripts, outputs, and job states survive a restart.

**Orphaned work is reaped before reads are served.** A job left in `pending` or
`running` by a previous process has no worker, so it is failed with a reason
rather than reported as a job that will never finish. The reap runs once per
store from each server's startup lifespan (HTTP and Streamable-HTTP MCP both
enter it) and, on the lazy path, the first time the executor starts from
submission/enqueue - so a restarted server that only answers status/`/health`
requests after the reap still reports the orphaned rows correctly. This assumes
**one owning process per store** - two processes sharing one `TEXTFLOWKIT_DB`
would reap each other's live jobs. See the [architecture guide](architecture.md)
for the full lifecycle, ownership, and checkpoint map.

## Concurrency

Each submission used to start an unbounded thread. Jobs now run on a fixed worker
pool:

```bash
TEXTFLOWKIT_MAX_CONCURRENCY=1   # default
```

The default is **1** deliberately. A single model call saturates a GPU (Whisper)
or holds a CPU-bound native run (Whistle) on its own, so parallel jobs contend for
that resource rather than finishing sooner.

**Raising the bound does not by itself parallelise transcription.** Model inference
is serialized per engine *instance*: `WhisperEngine.transcribe` holds a lock across
the whole `model.transcribe` call (`core/engine.py`), and identical
`(model, device, fp16)` arguments return the same cached instance, so jobs with the
same arguments share one lock. Their inference runs one job at a time however many
workers exist.

What a higher bound does buy: while one job holds the inference lock, another job can
be downloading, decoding with ffmpeg, or writing output, and jobs pinned to
*different* engine instances (a different `model` or `device`) hold separate locks,
so their inference is not serialized against each other. So raise it for I/O-bound
work, or for mixed-model or mixed-device batches - not for CPU-bound Whisper, whose
inference serializes on that same lock exactly as it does on a GPU.

## Cancellation

`cancel_job` (MCP) and `POST /jobs/{id}/cancel` (HTTP) stop a job. Cancellation is
**cooperative**, and it behaves differently depending on job state - deliberately,
because these are genuinely different situations:

| Job state | Behaviour |
|---|---|
| `pending` (queued, not started) | Cancelled immediately. The worker skips it; it never runs. |
| `running` | `cancel_requested` is set. Download progress and ffmpeg decode check it during work; model inference and postprocessors stop at their **next stage boundary**. Until then it stays `running` with `progress: "cancelling"`. |
| terminal | Refused, with the current state and a reason. |

**The honest limit:** a job inside a single long model call cannot be interrupted
mid-call. Download hooks and the ffmpeg process respond during acquisition and
decode, but cancellation during a 20-minute Whisper call takes effect when that
call returns. The API reports `cancelling` rather than claiming an instant stop
it cannot deliver. The default Whistle engine is the exception: a
running Whistle run polls for cancellation between clips and terminates its exact
owned child process, bounded by a per-clip timeout — so a long Whistle job stops
promptly, while a single long `openai-whisper` model call is still only
cancellable at its next stage boundary.

## Export formats

Two paths, because two kinds of output:

| | Formats | Returned |
|---|---|---|
| **inline** (`get_transcript`, `GET /transcript`) | txt, srt, vtt, md, json | as text in the response |
| **export** (`export_transcript`, `POST /jobs/{id}/export`) | all of the above **plus docx, pdf** | written to disk |

Binary formats cannot be returned inline, and asking for one that way returns a
clear message rather than failing deeper down.

```bash
python -m pip install "textflowkit[export] @ https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/textflowkit-0.1.20-py3-none-any.whl"  # python-docx + reportlab
curl -X POST "http://127.0.0.1:8767/jobs/$ID/export?formats=docx&formats=pdf"
```

```jsonc
// MCP
{"job_id": "...", "output_dir": "./out", "formats": "docx,pdf,srt"}
```

Both renderers emit the **finished** data model: speaker labels and translated
text are included, with the source line kept alongside the translation so a
reader can see both. `formats` on the HTTP export is an explicit query parameter
- a bare `list[str]` on a POST is treated by FastAPI as a request *body* field,
which silently ignored the argument.

## Translation and speaker labels

Both are opt-in stages that run after transcription, both write into fields the
transcript model already had, and both **fail loudly when unavailable** rather
than returning output that quietly lacks the feature.

### Translation

```bash
export TEXTFLOWKIT_TRANSLATE_MODEL=your-local-ollama-model
textflowkit transcribe "$URL" --translate-to Spanish
```

Translation requires an explicit `TEXTFLOWKIT_TRANSLATE_MODEL`; there is **no
default model** and textflowkit will not silently choose a cloud model. The
default Ollama host is `http://127.0.0.1:11434`, but a model tagged `:cloud`
can send transcript text beyond that local host. Likewise, setting
`TEXTFLOWKIT_OLLAMA_HOST` to a remote server sends text to that host. `doctor`
reports the selected model and route, and each translated transcript records
the route in metadata. Choose a local model if transcripts must stay on this
machine.

Requests are **batched** (20 segments per round trip), and if a batch comes back
unparseable the chunk is retried one segment at a time - correctness does not
depend on the model obeying a format. Identical text is cached, which matters
because transcripts repeat phrases.

The result length is checked against the input, so a misbehaving model cannot
shift text onto the wrong segment. An unreachable backend raises; it never
returns the source text as a translation.

Ollama translation requires a successful completion envelope (`done: true`,
`done_reason: "stop"`) with string response text. Incomplete or malformed
generations fail before caching or segment updates. Per-item fallback recovers
numbering/format errors only; it does not hide terminal generation failures.

`translation` metadata is recorded on the transcript (backend, route, target, how many
segments were translated).

### Speaker labels

Requires the optional `diarize` extra (`pip install "textflowkit[diarize] @ https://github.com/scottconverse/textflowkit/releases/download/v0.1.20/textflowkit-0.1.20-py3-none-any.whl"`) and a
Hugging Face token with access to the pyannote model. Missing either one **fails
the job with an actionable message** - verified over both the CLI and MCP.

The token and the optional device have to be set **before** the command, in the
shell that runs it: the process reads the environment once, at startup, so an
assignment placed after the command (or in a different window) has no effect on
that run.

Linux, macOS, WSL, or Git Bash:

```bash
export HF_TOKEN='hf_xxxxxxxx'            # required: the model is gated
export TEXTFLOWKIT_DIARIZE_DEVICE=cuda   # optional; ROCm also appears as cuda in torch
textflowkit transcribe "$URL" --diarize
```

Native Windows PowerShell:

```powershell
$env:HF_TOKEN = 'hf_xxxxxxxx'            # required: the model is gated
$env:TEXTFLOWKIT_DIARIZE_DEVICE = 'cuda' # optional; ROCm also appears as cuda in torch
textflowkit transcribe .\clip.wav --diarize
```

In PowerShell `$URL` is a variable reference rather than a literal, so pass the
real path or URL there - the example uses a local file. POSIX shells also accept
a one-off prefix, `HF_TOKEN='hf_xxxxxxxx' textflowkit transcribe clip.wav
--diarize`; PowerShell has no `VAR=value command` prefix, so it needs the `$env:`
assignment on its own line.

Each segment takes the speaker with the greatest time overlap. A segment with no
overlapping turn is left **unlabelled rather than guessed at**, and exact ties go
to the earlier turn so the result is deterministic.

**Honest limit:** the live pyannote path is not covered by CI. No CI runner has
the gated model, so assignment logic is tested with a stub. A Windows ROCm
development-machine run was verified separately; it does not establish that
every user's gated-model access or GPU setup will work.

## Reading a long transcript

Returning a whole transcript is a context problem. A 19-minute video is already
~51 KB of JSON (~214 segments); a multi-hour recording is several hundred KB
dropped into a model's context in one tool result, mostly irrelevant to the
question being asked.

`get_transcript` accepts a slice, and `search_transcript` finds a phrase:

| Parameter | Meaning |
|---|---|
| `offset` | skip this many segments **within the selected range** |
| `limit` | return at most this many |
| `start` / `end` | restrict by time in seconds (inclusive) |
| `include_words` | include source-language word timings in JSON; default `false` on MCP and HTTP reads |

Saved JSON, SQLite job records, and resume checkpoints retain word timings even
when `include_words=false`; the option reduces response size, not storage size.
In one short reviewer sample, transcript JSON grew from 508 to 1,641 bytes
(roughly threefold); the multiplier varies with segment and word counts.
If the transcript was translated, the optional word timings still refer to the
**original spoken language**, not the translated segment text. The Python API
also retains the original word timings.

Filtering is time first, then offset/limit inside that window - `offset` counts
from the start of the requested range, not the start of the transcript. Time
selection keeps whole segments whose intervals **overlap** the inclusive window;
it never trims a segment or a subtitle cue to the exact `start`/`end` seconds.
`offset` counts **visible** segments inside the window, after hidden filtering.

A slice reports `total_segments` (visible segments in the window), `returned`,
and `has_more`. **What carries the "keep going" information differs by surface:**

- **MCP** (`get_transcript`) adds a human-readable `next` string when more
  segments remain.
- **HTTP JSON** (`format=json`) returns `{job_id, total_segments, offset,
  returned, has_more, start, end, transcript}` but **no `next` field**; a client
  continues by requesting `offset + returned` within the same `start`/`end`.
- **HTTP text** (`format=txt|srt|vtt|md`) returns the rendered text as the
  response body with **no paging metadata at all**. Discover page boundaries with
  `format=json` first, then fetch the text-format slice.

So counts are never silent, but only MCP supplies a `next` instruction: an HTTP
client that waits for one will stall, and one that ignores `has_more` will drop
the remainder.

```jsonc
// MCP
{"job_id": "...", "fmt": "json", "offset": 20, "limit": 20}
{"job_id": "...", "query": "neural network", "limit": 5, "context": 1}
```

```bash
# HTTP
curl "http://127.0.0.1:8767/jobs/$ID/transcript?format=srt&start=300&end=320"
curl "http://127.0.0.1:8767/jobs/$ID/transcript?format=json&offset=20&limit=20"
curl "http://127.0.0.1:8767/jobs/$ID/search?q=neural%20network&context=1"
```

`search_transcript` is substring matching (not fuzzy), case-insensitive by
default, and matches translated text as well as source text when a translation
is present. `context` includes neighbouring segments, which is usually what makes
a hit readable.

Verified against a real 214-segment transcript: paging returned 20 with
`has_more`, a 300-320s window returned 6 segments, and searching "neural network"
found 3 matches with timestamps.

## Input paths (unconfined by default)

Adapters accept a **local file path** from a caller — and there the caller may be
a model acting on untrusted content, not the machine's owner. By default, local
inputs are **not confined**: the process may read any file its Windows or POSIX
account can read. Set an input root when callers are less trusted than that
account:

- Nothing is confined unless you set `TEXTFLOWKIT_INPUT_ROOT`. By default an
  adapter has the same access to the machine as the person who started it,
  which is the point: an agent running on your behalf can reach your files.
- Once `TEXTFLOWKIT_INPUT_ROOT` is set, paths outside that root, including
  `..` and symlink escapes, are rejected before the file is read.
- A confined input must be **self-contained media**. With an input root set, the
  decode is restricted to FFmpeg's self-contained starting formats — `wav`, `mp3`,
  `mov`/`mp4`/`m4a`, `matroska`/`webm`, `ogg`, `flac`, `aac` (FFmpeg's demuxer
  names, see `ffmpeg -demuxers`) — via `-format_whitelist`. A file that is
  instead a playlist or manifest (HLS/M3U, MPEG-DASH, an ffmpeg concat script)
  is refused by FFmpeg, even when it is inside the root: it names other files
  that the decoder would open, and those references cannot be checked against
  the root once the input has been copied into scratch. Detection is not by
  extension — renaming the file does not change it. **Both** decode tools are
  restricted this way: FFmpeg's decode and the `ffprobe` duration check carry the
  same self-contained demuxer whitelist. The restriction holds on a **resume**
  whose reacquired audio is decoded again, because the resume path stages the
  confined input and applies the same whitelist; a stage whose output is already
  recorded durable is reused and never re-decoded at all.

  **What this is not.** The whitelist bounds what a confined input's *decode* can
  open; it is not an OS sandbox, and it does not make an untrusted root safe to
  point at. The root's own directories must still be kept from untrusted local
  mutation, and the process keeps the full access of the account that started it
  outside the decode. With no input root set there is no boundary at all: the
  owner's own runs (CLI, MCP, HTTP under the developer profile) are deliberately
  unconfined and decode playlists, manifests, and anything else FFmpeg already
  decoded, exactly as before. Nothing here is a claim of complete URL-egress
  protection; that belongs to the production egress-proxy requirement below, and
  a local-file job needs no egress.

```bash
TEXTFLOWKIT_INPUT_ROOT=/srv/media textflowkit-mcp --transport http
TEXTFLOWKIT_INPUT_ROOT=/            # no practical confinement
```

Neither the CLI nor the adapters confine by default: the caller is the
principal.

## Output paths

Adapters accept a destination directory from a caller — a CLI user, an HTTP
client, or a model. By default, an explicit destination may be anywhere the
process account can write. An **allowed root** applies only when configured:

- Nothing is confined unless you set `TEXTFLOWKIT_OUTPUT_ROOT`. The default is
  the current working directory, but a caller may still ask for any path the
  operator could write; only an explicit root imposes a boundary.
- When unset, the current working directory is the *default destination*, not a
  boundary. The CLI's default of writing where it was run still works, but an
  explicit absolute path elsewhere is allowed.
- When `TEXTFLOWKIT_OUTPUT_ROOT` is set, `..` segments, absolute paths outside
  the root, and symlinks that escape are rejected with an actionable error
  (`422` on HTTP; an `error` field on MCP).

```bash
# confine every write from a server to one directory
TEXTFLOWKIT_OUTPUT_ROOT=/srv/transcripts textflowkit-mcp --transport http
```

## Why jobs, not blocking calls

A 19-minute video would otherwise hold a request open for minutes. Returning a
job id immediately means:

- stdio MCP polls in-process
- HTTP gets async for free
- a future website can queue work without interface changes
- cancellation and retries have somewhere to live

By default the job store is in-memory and bounded (`max_jobs=200`, terminal
jobs evicted first). Set `TEXTFLOWKIT_DB` to use the durable SQLite store for
restart-safe jobs and checkpoints. The SQLite store assumes one owning process.

## UI-only proofreading routes (introduced in v0.1.12)

In v0.1.20, select **Side-by-side AI comparison** for full-workspace reading with
equal **Original** / **AI-cleaned** columns. Narrow screens stack the two with visible
labels. Use **Back to results**, **Escape**, or **Original only** to exit; switching
jobs resets the view and focus. Timestamps, uncertainty highlights/reasons and
**Copy corrected text** / **Save corrected TXT** remain available.

These routes belong to the local UI session gate, not the developer HTTP or MCP
API. POST requires the existing `x-textflowkit-ui-capability` header. Host, peer
and Origin remain subject to the existing UI restrictions.

| Route | Behavior |
|---|---|
| `GET /ui/cleanup/models` | Installed local tags only; selected preference only if installed; never pulls models |
| `POST /ui/jobs/{id}/cleanup` | Body `{"model":"installed-local-tag"}` (max 4 KiB); completed jobs only; 202 admitted, 409 busy/not complete, 422 model/config/input error |
| `GET /ui/jobs/{id}/cleanup` | `none`, `running`, `done`, `error` or `stale`; fully validated separate variant and provenance when available |
| `GET /ui/jobs/{id}/cleanup/download` | Valid current variant as plain TXT attachment; 409 if none/stale |

Cleanup does not modify existing `/api` routes, original job JSON or original
downloads. Polling is background and job-scoped. There is no cancel endpoint.
See the user manual for time/token/output limits, crash lease expiry, local-only
endpoint rules and human review requirements.

A cold local full-UI verification (model unloaded before start) completed 39
segments in three chunks; four segments changed. The original JSON and segment
IDs/timestamps were preserved, and visible comparison plus corrected TXT save
were verified. This validates one workflow run, not accuracy. Review against
audio; AI guesses are not audio-verified.
