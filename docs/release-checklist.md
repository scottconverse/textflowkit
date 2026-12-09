# Release verification checklist

## v0.1.20 optional Cohere Transcribe 2 engine release

Core 0.1.20; fonts remain 0.1.6 unchanged. Adds the opt-in `cohere` engine (Cohere Transcribe 2 through Hugging Face `transformers`, pinned model revisions, `cohere` extra not in `all`) and moves the Windows installer build's pinned FFmpeg download to a byte-identical mirror release with unchanged size and SHA-256. Whistle remains the default and the no-telemetry policy is unchanged. The installer does not bundle the Cohere stack. See [the documentation preparation note](verification/documentation-surfaces-20261209.md) for this unit's checks.

Run the affected release checks from the candidate root, with `LOCALAPPDATA`, temp and pytest basetemp isolated outside the repository:

```powershell
python scripts/verify_release_versions.py --tag v0.1.20
python scripts/verify_readme_release.py --version v0.1.20
python -m pytest -p no:cacheprovider --basetemp "C:\path\outside-checkout\pytest-v020" tests/test_release_surfaces.py tests/test_verify_release_versions.py tests/test_readme_release_guard.py tests/test_release_manifest.py tests/test_publish_manifest_wiring.py tests/test_readme_layout.py tests/test_engine_cohere.py tests/test_windows_payload.py
python -m ruff check .
```

### Required delivery and Windows acceptance

- Require green PR CI and exact merged-main CI before tagging v0.1.20. v0.1.20 is published on GitHub only (Scott's decision, 2026-12-09): do not approve the `pypi` deployment. Attach the exact CI-built core artifacts and the unchanged fonts 0.1.6 bytes to the GitHub release, with `SHA256SUMS` from `scripts/write_release_manifest.py`, and verify the uploaded hashes.
- Build `TextFlowKit-0.1.20-windows-x64-setup.exe` from the immutable v0.1.20 tag and the exact release wheel, with the bundled dependencies installed only from pinned wheels (`--dependency-wheels`). The FFmpeg archive comes from the `mirror-ffmpeg-n9.0.2-27-g7e93014c5b` release and must match the pinned size and SHA-256. Validate the complete staged payload; keep original v0.1.13 dependency-source/notice snapshot filenames and hashes. Sign the EXE before writing checksums. Publish the signed EXE, payload manifest, `WINDOWS-SHA256SUMS`, actual `WINDOWS-README.md` receipt and matching sources/notices together only after acceptance.
- Exercise actual isolated EXE installation: one current core distribution/version, fonts 0.1.6 unchanged, native Whistle timed-speech selftest, privacy guards and browser workspace launch with version 0.1.20. Check that the installed workspace lists the `cohere` engine as an optional extra that is not installed.
- Clean-install the release wheel (by its GitHub URL) with the `cohere` extra and run the Cohere Nano selftest; clean-install `textflowkit[export,mcp,http]` and run `doctor`, `selftest` and an actual PDF export.
- Verify the deployed website and its v0.1.20 links after publication; recheck RUM/NEL-disabled settings and response headers. Historical v0.1.19 acceptance does not establish these results.

## Historical v0.1.19 audit-remediation release

Core 0.1.19; fonts remain 0.1.6 unchanged. Whistle remains the default and the no-telemetry policy is unchanged. Repairs cover checkpoint recognition identity, complete Ollama translation envelopes, browser recovery/races/URL validation, import-free optional-package reporting in `doctor`, isolated native mutex tests and stale installed core metadata cleanup.

**Reusable evidence:** the remediation baseline at `2a5e747` records 2189 passed, 18 skipped, Ruff and a fresh non-editable wheel smoke across CLI, MCP, HTTP and served UI. That wheel was built at `4dd8bcc`; the final baseline commit changes tests only. Reuse this evidence for unchanged behavior; it is not v0.1.19 publication, installed EXE, screen-reader or owner-app acceptance. See [the documentation preparation note](verification/documentation-surfaces-20261021.md) for this unit's affected checks.

Run the affected release checks from the candidate root, with `LOCALAPPDATA`, temp and pytest basetemp isolated outside the repository:

```powershell
python scripts/verify_release_versions.py --tag v0.1.19
python scripts/verify_readme_release.py --version v0.1.19
python -m pytest -p no:cacheprovider --basetemp "C:\path\outside-checkout\pytest-v019" tests/test_release_surfaces.py tests/test_verify_release_versions.py tests/test_readme_release_guard.py tests/test_release_manifest.py tests/test_publish_manifest_wiring.py tests/test_readme_layout.py
python -m ruff check .
```

### Required delivery and Windows acceptance

- Require green PR CI and exact merged-main CI before tagging v0.1.19. Publish the exact tagged core artifacts, verify uploaded hashes/versions and reuse the unchanged published fonts 0.1.6 bytes under the existing drift guard.
- Build `TextFlowKit-0.1.19-windows-x64-setup.exe` after core publication from the immutable v0.1.19 tag and exact published wheel. Validate the complete staged payload; keep original v0.1.13 dependency-source/notice snapshot filenames and hashes. Publish the EXE, payload manifest, `WINDOWS-SHA256SUMS`, actual `WINDOWS-README.md` receipt and matching sources/notices together only after acceptance.
- Exercise actual isolated EXE installation and upgrade metadata cleanup: one current core distribution/version, fonts 0.1.6 unchanged, native Whistle timed-speech selftest, privacy guards and browser workspace launch. Preserve/recheck saved databases, jobs, transcript/output hashes and recovery backups. Record separately any authorized owner app upgrade and its observed installed version/behavior.
- In the installed browser, check full-workspace comparison at 1280px, labeled stacking without horizontal overflow at 336px, Back/Escape/Original-only exits, job-switch focus, timestamps, uncertainty reasons and corrected copy/save. Check visible transcript-fetch recovery, stale-search/source/upload/submission guards, retained retry upload and HTTP(S) URL validation. Record polite terminal error/cancellation behavior; automated live-region assertions do not establish real screen-reader acceptance.
- Verify the deployed website and its v0.1.19 links after publication; recheck RUM/NEL-disabled settings and response headers. Record actual results, immutable candidate identity, checksums and matching sources in the versioned release assets; keep tagged documentation durable and do not infer acceptance from a download link. Historical v0.1.18 acceptance does not establish these results.

No new full-suite, long-media accuracy, physical microphone, optional-model quality or additional platform run is implied by this metadata/docs unit. Require CI and changed-artifact acceptance for the release.

## Historical v0.1.18 full-window comparison release

v0.1.18 opens side-by-side AI comparison across the full browser workspace, with equal Original/AI-cleaned columns and labeled stacking on narrow screens. Back to results, Escape, or Original only exits comparison; switching jobs resets the view and focus. Timestamps, uncertainty highlights/reasons and corrected copy/save remain available. Contextual proofreading and uncertain-source preservation were introduced in v0.1.17. Whistle remains the default; engine, streaming, privacy and fonts 0.1.6 behavior are unchanged. Required exact-commit CI and installed-artifact acceptance remain release gates.

Run from a clean candidate checkout with its development environment:

```powershell
python scripts/verify_release_versions.py --tag v0.1.18
python scripts/verify_readme_release.py --version v0.1.18
python -m ruff check .
python -m pytest
```

Require green PR CI and exact merged-main CI before tagging. Verify published hashes, fresh installed versions and the deployed website. Reuse unchanged engine/source evidence with its original identity; do not claim a new meeting-accuracy or live YouTube run unless actually performed.

### Published Windows v0.1.18 acceptance

The published `TextFlowKit-0.1.18-windows-x64-setup.exe` was built from immutable tag v0.1.18, commit `d2bbcfc`, and the exact published core wheel. The publication [WINDOWS-README.md](https://github.com/scottconverse/textflowkit/releases/download/v0.1.18/WINDOWS-README.md) records actual isolated EXE installation, version 0.1.18, native Whistle timed speech, privacy guards and browser workspace launch (HTTP 200 and version 0.1.18). It records no owner binary upgrade for that release at publication time and does not attest to later owner operations. The payload manifest, `WINDOWS-SHA256SUMS` and matching dependency-source/notice assets accompany that release; original v0.1.13 dependency snapshot filenames and hashes are unchanged.

For future Windows candidates, build after tagged core publication from the immutable tag and exact published wheel; validate the staged payload and publish the installer with its manifest, checksums, receipt and matching source/notice assets. Actual EXE installation or authorized owner upgrade must pass version readback, native Whistle speech selftest and local browser UI launch, full-workspace comparison with equal columns at 1280px and no horizontal overflow with labeled stacking at 336px, Back/Escape/Original-only exits, job-switch focus reset, and preserved timestamps/review reasons/corrected copy/save. Record only tests actually performed. The v0.1.18 publication receipt does not enumerate those installed comparison/navigation checks; do not treat it as proof of them or of a later owner upgrade. Preserve historical receipts and hashes.

Website RUM and NEL were verified disabled in production on 2026-10-20; recheck the deployed page and response headers after publication. Necessary functional network traffic and hosting-provider operational/security logs are distinct from visitor telemetry.

## Historical v0.1.17 contextual proofreading release

v0.1.17 improves optional local AI proofreading: contextual corrections, preserved uncertain source words, highlighted review spans and review markers in corrected text. Whistle remains the default; transcription, streaming, no-telemetry controls and fonts 0.1.6 are unchanged. Required exact-commit CI and installed-artifact acceptance remain release gates.

Run from a clean candidate checkout with its development environment:

```powershell
python scripts/verify_release_versions.py --tag v0.1.17
python scripts/verify_readme_release.py --version v0.1.17
python -m ruff check .
python -m pytest
```

Require green PR CI and exact merged-main CI before tagging. Verify published hashes, fresh installed versions and the deployed website. Reuse unchanged engine/source evidence with its original identity; do not claim a new meeting-accuracy or live YouTube run unless actually performed.

### Windows v0.1.17 acceptance and final release requirements

After tagged core publication, build the installer from the immutable v0.1.17 tag and that exact published core wheel. Validate the full staged payload, compile and publish `TextFlowKit-0.1.17-windows-x64-setup.exe` under the v0.1.17 release with the payload manifest, `WINDOWS-SHA256SUMS`, `WINDOWS-README.md` and matching unchanged dependency-source/notice snapshots. Do not relabel the v0.1.13 dependency snapshot filenames or hashes.

Before accepting the Windows assets, an actual EXE installation or owner upgrade must pass version readback, native Whistle speech selftest and local browser UI launch. Record only tests actually performed. Record completed results in the release WINDOWS-README.md; prior acceptance records remain historical.

Website RUM and NEL were verified disabled in production on 2026-10-20; recheck the deployed page and response headers after publication. Necessary functional network traffic and hosting-provider operational/security logs are distinct from visitor telemetry.

## Historical v0.1.15 developer-tooling patch

Core 0.1.15; fonts 0.1.6 reused. Only DeepSeek worker policy, historical runner effort settings and current documentation/version metadata change. Native headless Codex LOW effort was verified against the exact 1017 model with a successful real tool call; previous off/none receipts remain historical. Run version/README guards, affected release tests, Ruff and required CI; require exact merged-main CI before tagging. Verify publication hashes, fresh installed versions and the live website. Owner-authorized Windows follow-up: rebuild from the immutable v0.1.15 tag and published wheel, validate the full payload, verify actual isolated EXE install/version/speech/UI behavior, publish Windows checksums and matching unchanged dependency-source snapshots, and update current download links. See [Windows v0.1.15 acceptance](verification/windows-installer-v015-20261020.md).

## Historical v0.1.14 documentation-only patch

Core 0.1.14; fonts 0.1.6 reused unchanged. This release changes developer workflow documentation and current version metadata only, not application logic/dependencies. Run `python scripts/verify_release_versions.py --tag v0.1.14`, `python scripts/verify_readme_release.py --version v0.1.14`, affected release-surface tests and required CI. Merge only after green PR CI; require exact merged-main CI before tagging/publishing. Verify published distribution hashes, fresh installed version and the deployed website.

The verified Windows installer and its corresponding sources/notices remain v0.1.13; keep those download links explicitly versioned. Do not relabel/rebuild unchanged installer artifacts merely for this documentation patch. Reuse unaffected v0.1.13 native/live evidence with its original commit/version and do not claim a new live YouTube or native accuracy verification for v0.1.14. No changes to the live-check script or its requirements.

## Historical v0.1.13 release preparation

Core is 0.1.13; fonts remain 0.1.6, unchanged. Run the existing guards from the candidate root:

```powershell
python scripts/verify_release_versions.py --tag v0.1.13
python scripts/verify_readme_release.py --version v0.1.13
python -m pytest tests/test_release_surfaces.py
```

### Windows installer source and publication gate

Use [the source verification record](verification/windows-sources-20261019.md) and the three pinned notice/index/instruction assets in packaging/windows/source-materials.json. Stage those small assets into the private runtime, regenerate its file manifest, then rebuild the EXE. Publish the three matching source ZIPs, notices, source index and build instructions alongside the EXE and Windows SHA-256 manifest. Verify GitHub's uploaded asset digests before closing issue #31. Never upload failed scratch bundles. The EXE is unsigned; preserve existing Windows protections.

### Whistle core behavior in v0.1.13

Native Whistle decode is limited to 15-second inputs: 11-second owned cores with up to
two seconds of context per side. Short 4-11-second interior gaps are checked with a
bounded, differently framed native decode, and words are added only between two
matching timed anchors; long pauses are skipped and extra calls are capped per core.
Shared-context word ownership is reconciled one-to-one so real repetitions survive,
and slight backwards timestamp estimates are repaired rather than dropped. Progress
schema 2 persists seam context so a resume assembles like an uninterrupted run;
schema-1 partial progress is refused and must restart, while completed transcripts are
not rewritten. Whistle remains the default engine and the pinned model/backwards-runtime
pins are unchanged.

The two previously reported long omissions on the verification meeting were restored,
and both were confirmed missing under the former 30-second plan. The prior 30-second
input plan, old partial-progress restart and both restored passages are covered by the
[Whistle coverage note](verification/whistle-coverage-20261019.md): 1310 cores, 34,723
words, 62 gap checks (7 accepted, 53 words), exact resume at cores 350 and 700, zero
invalid bounds and zero backwards starts, 113 focused tests passing, and 2,097 full-suite
passes with 18 skips not counted as passes. That note records proof tiers: the fresh
whole-meeting native run (1310 cores, 18 min 34 s) loaded seam=1 before the final
assembly change, the final seam=2 public engine consumed the actual saved native
outputs and real gap calls, and resume replayed hash-bound outputs without a second
native decode. It is not human WER and does not claim perfect accuracy; spelling errors
remain.

## Historical v0.1.12 release preparation (not current instructions)

> **Historical only — not current instructions.** The checks, commands, and version references in this v0.1.12 section are retained for the record and must not be used for the current release.


Core is 0.1.12; fonts remain 0.1.6. Run the existing guards from the candidate root:

```powershell
python scripts/verify_release_versions.py --tag v0.1.12
python scripts/verify_readme_release.py --version v0.1.12
python -m pytest tests/test_release_surfaces.py
```

The native Windows installer has been built and tested locally. The installer recipe ships in v0.1.12; the EXE remains local-only until unresolved corresponding-source compliance review is cleared. No public installer download link is available.

Optional UI-only local Ollama cleanup preserves originals and saves separate variants.
The recorded real run completed 39 segments with four changes; AI guesses were not
audio-verified. Ollama and cleanup models are optional and are not bundled.

Optional live streaming is Windows x86_64 only and off by default. Check its
public Python API, packaged browser assets, and `streaming` extra in the release
artifacts during release packaging verification. Preserve ordinary
standalone defaults. Distinguish local 65 s/300 s native core runs and the 12 s UI
WebSocket run (prerecorded PCM fed at real time) from browser lifecycle checks
using fake audio. No physical microphone, live Linux/macOS, non-English native
run, or public website streaming verification is claimed. The public site
remains static documentation.

Version/docs guard results do not replace packaging, exact-commit CI, or
publication checks. The gates below still apply before committing the candidate,
pushing, merging, tagging, and publishing.


Deterministic GitHub CI and live YouTube evidence are **different gates**. The
live check runs on a Windows maintainer machine, not a GitHub-hosted runner.
The [hosted attempt on 2026-09-23](https://github.com/scottconverse/textflowkit/actions/runs/35805762808)
failed when YouTube required bot confirmation. A local Windows run passed, but
neither result verifies the other 12 recognized sites.

1. Start from a **committed, clean candidate checkout** on Windows. Use a Python
   environment with textflowkit, `yt-dlp`, the `whisper` extra (`pip install
   "textflowkit[whisper]"`), and ffmpeg/ffprobe installed; see
   [install notes](install.md). The script refuses uncommitted changes so
   its receipt identifies the code that ran. It pins `--engine whisper` and uses
   Whisper `tiny` on CPU — not the product default engine, which is Whistle —
   because the default clip's measured word was observed with
   openai-whisper; no ROCm GPU setup is required. The script does not supply
   browser cookies; YouTube may still challenge any particular network or run.
2. Run `ruff check .` and `python -m pytest` on the candidate commit. Confirm
   the Windows/Linux/macOS Python matrix and installed-wheel smoke pass in the
   deterministic [CI workflow](../.github/workflows/ci.yml).
3. From the repository root in PowerShell, write a live receipt **outside** the
   checkout. With the documented `.venv` setup:

   ```powershell
   $receipt = Join-Path $env:USERPROFILE ("Documents\textflowkit-youtube-" + (Get-Date -Format "yyyyMMdd-HHmmss") + ".json")
   .\.venv\Scripts\python.exe scripts\smoke_live_youtube.py --receipt $receipt
   if ($LASTEXITCODE -ne 0) { throw "Live YouTube check failed; do not claim a pass" }
   Get-Content -LiteralPath $receipt
   ```

   The script runs the candidate checkout's source through the real CLI, URL
   acquisition, ffmpeg, Whisper, and JSON rendering. It requires
   `platform=youtube`, at least one nonempty
   timestamped segment, **and recognizable spoken content**. By default it
   requires the whole word `elephants`, which the documented default clip is
   observed to say in its first segment with `--engine whisper --model tiny`.
   Pointing `--url`
   at any other clip requires
   `--expect-text "<a word or short phrase you expect to hear>"`: the run is
   refused, before it touches Git, the network, or a model, because a word from
   the default clip proves nothing about a different one. The expected text is
   matched against the concatenated segment text as whole words; case,
   punctuation, and segment boundaries are ignored, but word boundaries are
   not, so `elephant` does not match `elephants` and neither matches
   `elephantiasis`. This asserts that this one URL yielded speech a human
   recognizes — it is not a transcript-accuracy certification, and it is not
   evidence about the other 12 recognized sites. The receipt records UTC time,
   candidate Git commit, Windows/Python runtime, URL, model/device, the
   expected text and whether it came from the default clip or the caller, the
   assertion's scope and result, segment count, and transcript SHA-256. It does
   **not** record the transcript. Its default timeout is 300 seconds; `--url`,
   `--engine`, `--model`, `--device`, `--expect-text`, and `--timeout` may be overridden
   deliberately and are reflected in the receipt. No success receipt is written
   on failure, including a content mismatch.
4. Keep the receipt with the release evidence, not in the public repository.
   If YouTube blocks access, the video changes, or transcription drifts, record
   the failure and investigate. Do **not** replace a failed live run with a
   green mocked URL test, an old receipt, or the blocked GitHub-hosted attempt.
   A new public fixture URL requires review and an updated script/checklist —
   in particular a new default URL needs a new observed default word, since
   `elephants` belongs to the current one.
   Receipts written before the content assertion existed — the v0.1.5 receipt
   among them — record platform, timestamps, and hashes only: a nonempty timed
   segment was accepted then. Read one as shape evidence for that commit, never
   as evidence of recognized speech, and do not carry it forward as a
   content-verified receipt for a later release. Only receipts that contain
   `content_assertion` make the content claim.
5. After merging, re-run the local check on the **merged, clean `main` commit**;
   a pre-merge branch receipt does not identify the release commit. Only if the
   current live receipt, deterministic merged-main matrix, and release asset
   hashes agree with that commit may release notes claim a
   live YouTube check. State its date/commit/receipt and distinguish this one
   URL from the other 12 recognized platforms. Do not describe GitHub-hosted
   YouTube automation as a passing gate.

The script deletes its temporary media and transcript after producing the
receipt. It does not upload cookies, media, or transcripts to GitHub.

## Local browser interface (`textflowkit-ui`)

The local browser interface ships in the core package from v0.1.10, so its
packaging and launch are part of the release:

1. Confirm the wheel carries the UI: the `ui/static` assets (`index.html`,
   `app.css`, `app.js`) and the `ui/` modules are in the built **wheel** (not only
   the source tree), and `textflowkit-ui` is declared in `[project.scripts]`
   pointing at `textflowkit.ui.launcher:main`. `tests/test_ui_packaging.py`
   covers this against a real wheel build.
2. Confirm the declared core version (`pyproject.toml` `[project].version`) and
   the runtime version (`textflowkit.__version__`) agree; the launcher's
   `--version` and the `/ui/capabilities` payload read the runtime version. A
   mismatch means the UI would label itself with the wrong version.
3. Launch check on Windows: `textflowkit-ui --no-browser --port <free>` starts,
   serves the workspace on `127.0.0.1`, and `Ctrl+C` stops it; a second launch
   against the same database opens the already-running UI instead of a competing
   server; **Stop server** drains rather than cancelling.
4. Cross-platform coverage is the deterministic CI matrix (Windows/Linux/macOS)
   plus the installed-wheel smoke — **not** a live UI run on every platform. The
   live UI browser proof in the record is native **Windows**; do not describe it
   as a live Linux or macOS UI run.

## PyPI publication

After merged-main CI and the local release checks pass, push an annotated final
version tag (for example `v0.1.13` for this release) on that verified
`main` commit. Do **not**
create or publish a GitHub release manually. The tag push triggers
[`publish-pypi.yml`](../.github/workflows/publish-pypi.yml). It verifies the
tag, the core version, the fonts version contract, and ancestry on `main` with
[`scripts/verify_release_versions.py`](../scripts/verify_release_versions.py),
and it requires both of the
README's release claims — the displayed **Current release** link and the
`## Status` opening claim — to name the version being published (see below); it
then requires a completed, successful `push` run of
[`ci.yml`](../.github/workflows/ci.yml) on `main` whose `head_sha` is the
exact tagged commit, using
[`scripts/verify_release_ci.py`](../scripts/verify_release_ci.py) with the
workflow's `GITHUB_TOKEN` and `actions: read`. A pull-request run, a run for a
different commit, a run still in progress, or a failed run all stop the build
before any distribution is built or uploaded, and an API error or an
unreadable response stops it too. Only then does it build the core
distributions, resolve the fonts package against PyPI (see the fonts version
contract below), publish the projects that need publishing — `textflowkit-fonts`
first, and only when its declared version is new, then `textflowkit` — using
PyPI Trusted Publishing, then hash the downloaded distributions with
[`scripts/write_release_manifest.py`](../scripts/write_release_manifest.py) and
creates a **draft** GitHub release with those exact artifacts plus the resulting
`SHA256SUMS` asset. Only after the assets are attached does it make that release
public. The step refuses to write a manifest unless it finds exactly two wheels
and two sdists, each project's pair at the version expected for that project, so
a missing, duplicated, or stray artifact stops the release instead of publishing
misleading hashes.
`SHA256SUMS` is a release **asset**, a sidecar of the attached files; it is not
a table inside the release notes, which GitHub generates. Only releases published
after this step was added have one: v0.1.5 and earlier releases predate it and
have no manifest to compare.
No upload token is passed to CI. Both PyPI projects must have trusted publishers
for owner `scottconverse`, repository `textflowkit`, workflow
`publish-pypi.yml`, and environment `pypi`. The GitHub `pypi` environment
should require maintainer approval before an upload job can proceed.

### The fonts version contract (issue #15)

The fonts companion package is versioned on its own contract. A core release
that changes nothing in the fonts package has no reason to republish it, so the
fonts package may carry its own version: older than the core version being
released when an earlier fonts publication is reused, or newer when this release
ships a fonts change of its own. `scripts/verify_release_versions.py` requires
the core version to be the release tag and the fonts version to satisfy the
requirement the core `export` extra places on `textflowkit-fonts` — the range
pip actually resolves against.

The build job then resolves the fonts package from the index **before it builds
anything**.
[`scripts/fetch_published_fonts.py`](../scripts/fetch_published_fonts.py) reads
the version declared in `packages/textflowkit-fonts/pyproject.toml` and asks
`https://pypi.org/pypi/textflowkit-fonts/<version>/json`:

- **A 404 for that exact version means it is new.** The release builds the fonts
  wheel and sdist as usual and the `publish-fonts` job uploads them.
- **A published version is reused, never rebuilt.** The workflow downloads the
  two files PyPI recorded — the wheel and the sdist — over HTTPS, verifies each
  against the SHA-256 and the size in PyPI's own response, places them in
  `dist/fonts`, and skips the fonts upload job. The filename already exists on
  PyPI, PyPI rejects a duplicate upload, and this workflow deliberately does not
  hide that with `skip-existing`. The GitHub release therefore still carries the
  four distributions and `SHA256SUMS`, but the fonts files are the published
  bytes rather than a fresh build.

  Skipping the fonts upload does **not** skip the rest of the release. The core
  upload job needs both the build job and the fonts job, and it carries its own
  condition because GitHub skips a job whose `needs:` job was skipped: it
  continues when the fonts job uploaded a new version, or when it was skipped
  and the resolution reported a reuse, and it refuses to continue for a failed
  or cancelled fonts upload, a failed build, a cancelled run, or a skipped
  fonts job that was not a reuse. So a core release can never be published
  against a fonts version that is not on PyPI. The GitHub release job also
  carries its own condition, for the same reason: the skip propagation from the
  reused fonts job reaches it through `publish-main` and its skipped fonts
  dependency, so an implicit `success()` would suppress the release on the reuse
  path — v0.1.7 initially skipped the release even though core reached PyPI, and
  the recovery published it. It runs only on a `success` core upload, using a
  status check function so the reuse path is not suppressed, while a failed,
  skipped or cancelled core upload or a cancelled run still leaves the release
  uncreated.
- **Anything else stops the release before it builds or uploads.** A transient
  or 5xx answer, a response that is not JSON or has no file list, a release whose
  files are not exactly one wheel and one sdist for that version (a partial
  publication, a duplicate, an extra file), a file URL that is not HTTPS or does
  not name the file it serves, and a download that does not match the recorded
  digest all fail closed. A partial publication cannot be reused *and* cannot be
  published again, so the version has to be dealt with by hand.

Reuse also requires the tagged commit's fonts package to be the source that
produced those published files. The fetched sdist's payload is compared file by
file with `packages/textflowkit-fonts`, and any difference stops the release: the
checkout would otherwise claim content the published files do not have. A changed
fonts package needs a version bump in
`packages/textflowkit-fonts/pyproject.toml` so the change ships as its own fonts
release — the same rule `tests/test_release_surfaces.py` enforces for a fonts
version a release tag already published. One published member is not compared:
hatchling copies the repository root's `.gitignore` into the sdist root, so the
sdist carries a `.gitignore` the package directory does not have — the published
`textflowkit-fonts` 0.1.5 sdist is one — and that single member is builder
metadata that follows the repository root rather than this package. It is
exempt only while the package has no `.gitignore` of its own; a package
`.gitignore`, or any nested one, is compared like any other file.

The manifest script takes the two versions separately: `--version` pins the two
`textflowkit` artifacts (it is the release tag), and `--fonts-version` pins the
two `textflowkit-fonts` artifacts, defaulting to `--version` when it is not
given. The workflow passes both, reading the fonts version from the tagged
commit, so a reused fonts release is hashed as the bytes it actually published.
A caller that names only `--version` still requires the fonts package to match
it, and a caller that names neither still requires all four artifacts to carry
one version, exactly as before the fonts version could differ. Reuse is opt-in:
`--fonts-version` has to be passed deliberately, and on its own it is refused,
because pinning the fonts artifacts while leaving the core artifacts unpinned
says less than naming neither does.

Reusing an earlier fonts release means reusing the **original published bytes**:
the wheel and sdist already on PyPI, whose digests PyPI recorded. A rebuild is a
different file with different hashes, and PyPI rejects an upload whose filename
already exists, which is why the reuse path downloads and verifies instead of
building.

### The README release-claim guard

A distribution's long description is built from the README **at the tagged
commit** and frozen when PyPI accepts the upload. v0.1.5 was published with a
long description that still said "v0.1.4 release"; PyPI cannot rewrite an
uploaded release's metadata, so that text is immutable and the erratum in the
[user manual](user-manual.md) stands. It cannot be fixed retroactively — only a
later version carries a corrected description.

That bad text is the `## Status` section's opening paragraph
(`git show v0.1.5:README.md`), **not** the displayed release link: the README
makes the same version claim in two places, and they can disagree. Before the
tag is pushed, update both to the new version:

- the one primary
  `**Current release: [vX.Y.Z](https://github.com/scottconverse/textflowkit/releases/tag/vX.Y.Z).**`
  line — its displayed label **and** its target URL; and
- the `## Status` section's opening claim, `**vX.Y.Z release.** ...`, which must
  be that section's first paragraph and must be the only release claim in it.

The publish workflow's build job runs
[`scripts/verify_readme_release.py`](../scripts/verify_readme_release.py) with
the tag before it builds or uploads anything. It fails closed:

- a missing, duplicated, or malformed line or claim stops the release, as does a
  missing or duplicated `## Status` section, an empty one, a claim that is not
  its opening paragraph, and an unreadable README;
- each claim is checked against the version being published on its own. Getting
  the link right while `## Status` still names the old tag is the v0.1.5 defect
  and is a failure, and so is the reverse;
- naming the new version somewhere else in the README is not enough, and it
  never was: `v0.1.5` appears in several places on the page that must not ship.
  The release-surface test in `tests/test_release_surfaces.py` stays green on
  such a page, so this guard — not that substring check — is the gate.

The guard runs only in `publish-pypi.yml`. Ordinary pull-request CI must keep
passing before a release, and until a new version is staged the README
legitimately names the last published release; requiring a matching tag on
every `ci.yml` run would fail every unrelated pull request.

This guard does not verify the published PyPI page. It is a pre-release check on
the tagged commit's README, and v0.1.6 is the first release published with it in
place; the v0.1.5 page keeps the text it was uploaded with.

The automated gate is evidence about the exact tagged commit, and about
`ci.yml` only. It is not evidence about anything else:

- It says nothing about the live YouTube receipt. That remains the separate
  manual Windows gate in steps 1-5; a green hosted run never satisfies it, and
  steps 1-5 never substitute for the CI gate.
- It proves the tagged commit was a green `main` push, not that the tag is the
  current tip of `main`; the workflow still checks ancestry only. Tag the
  verified merged-main commit named by the live receipt.
- A GitHub-hosted run cannot test the other 12 recognized sites, so this gate
  does not extend any platform claim.
- If it stops a release, fix the cause and rerun the workflow; if the tag
  itself is wrong, delete and re-push it on the verified commit rather than
  moving an existing tag.

This is not a transaction across two PyPI projects and GitHub. If fonts upload
succeeds but core fails, **there is no public GitHub release**, but fonts are
already on PyPI. That partial state is recoverable the same way it is reached:
the fonts version is now published, so a rerun of the workflow reuses those two
files instead of building them, and the fonts upload job is skipped — but the
rerun only proceeds if the tagged commit's fonts package still matches the
published sdist, so a fonts change made while repairing the core failure needs a
new fonts version. Check whether any core files reached PyPI before retrying:
PyPI will reject duplicate filenames, and this workflow intentionally does not
silently skip them. Correct the cause and rerun only failed jobs when safe; if
some core files are present, reconcile their hashes against the original build
artifact and finish the missing files deliberately. If both PyPI uploads succeed
but draft creation or publishing fails, do not republish either PyPI project;
complete the GitHub draft and assets from the exact build artifact after hash
verification. Do not move the published version tag or claim a complete release
until all four PyPI files and all four GitHub assets match.

After publication, compare the `SHA256SUMS` release asset against the GitHub
release assets and the PyPI SHA-256 digests for **both** packages, and
clean-install the exact version with
`textflowkit[export,mcp,http]`. Run `doctor`, `selftest`, and an actual PDF export.
An install with `--no-deps` only proves distribution wiring, not transcription.

Never place an API token in this repository, a CI log, or a shell command line.
An upload is a separate public release action; passing CI alone does not
authorize it. Do not call a release complete if either package upload failed.
