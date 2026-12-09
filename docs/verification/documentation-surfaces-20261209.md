# v0.1.20 release preparation — 2026-12-09

Scope: core version 0.1.20 and the current README, landing page, install/user/integration manuals, architecture, streaming page and diagram, Windows packaging notes, changelog, roadmap and release checklist. Production changes in this release are the optional `cohere` engine (merged in #45) and the byte-identical FFmpeg mirror for the Windows installer build (merged in #46). Fonts remain 0.1.6, Whistle remains the default and no-telemetry controls are unchanged. The historical installer receipt on current surfaces now names the published v0.1.19 receipt.

## Evidence boundaries

These checks ran on the release branch before merge, tag and publication. They do not prove a published v0.1.20 artifact. The published installer must still be built from the immutable v0.1.20 tag and the exact published core wheel, then signed and accepted, as the [current checklist](../release-checklist.md#v0120-optional-cohere-transcribe-2-engine-release) requires. No real screen-reader, physical microphone, new long-media accuracy or owner-app upgrade check is claimed.

## Local checks performed

- `python scripts/verify_release_versions.py --tag v0.1.20`: passed; core 0.1.20, fonts 0.1.6 within the unchanged export requirement.
- `python scripts/verify_readme_release.py --version v0.1.20`: passed.
- Release-surface, version, README guard, manifest, publish wiring, README layout, Cohere engine and Windows payload tests: all passed. `python -m ruff check --no-cache .` and `git diff --check`: passed.
- Built the core wheel and sdist and the fonts 0.1.6 wheel outside the checkout. `scripts/smoke_installed_wheel.py` passed on the fresh non-editable wheel: all four entry points, including the served UI.
- Clean virtual environment: `pip install "textflowkit-0.1.20-py3-none-any.whl[cohere]"` resolved transformers 5.27.0, torch 2.15.0 (CPU) and torchaudio 2.11.1; `textflowkit selftest --engine cohere --model cohere-transcribe-2.0-nano` passed with timed speech.
- Windows installer candidate: `prepare_windows_payload.py` with an asset cache that did not contain the FFmpeg archive downloaded it from the `mirror-ffmpeg-n9.0.2-27-g7e93014c5b` release and accepted the pinned size and SHA-256. Inno Setup compiled `TextFlowKit-0.1.20-windows-x64-setup.exe`.
- The candidate EXE installed silently into a scratch directory. It held exactly one core distribution (0.1.20) and fonts 0.1.6. The installed launcher reported 0.1.20 and its native Whistle selftest produced timed speech. The installed browser workspace served HTTP 200, reported version 0.1.20, listed the `cohere` engine and both Cohere models, reported the `cohere` extra as not installed, had no horizontal overflow at 336px, and stopped through its controlled shutdown. Running the installed CLI with `--engine cohere` refused with the `pip install "textflowkit[cohere]"` instruction.
- Landing page served locally: version label and release link show v0.1.20; no page-level horizontal overflow at 336px.

The candidate EXE was a pre-publication test build and was not signed or published. The test install used separate data directories; the owner's Start Menu shortcut was restored afterward.

## GitHub-only publication (after tagging)

Scott decided on 2026-12-09 not to publish to PyPI, now or later. The tag's publish run built and passed its version, README and exact-commit CI gates; it was then cancelled at the `pypi` approval, so nothing reached PyPI. PyPI stays at 0.1.19.

- The run's CI-built `distributions` artifact (core 0.1.20 wheel and sdist, reused fonts 0.1.6 files) was attached unchanged to the v0.1.20 GitHub release, with `SHA256SUMS` from `scripts/write_release_manifest.py`. The fonts hashes equal the v0.1.19 release's.
- The Windows installer was built from a clean checkout of tag v0.1.20 and that release wheel. The first build pulled newer dependency versions, which would not match the v0.1.13 dependency-source snapshot, so it was discarded. The published build used `--dependency-wheels` with exactly the v0.1.19 dependency versions: 2,577 of 2,610 payload files equal the v0.1.19 payload. The rest are the TextFlowKit package, pip-generated console launchers and their RECORD files, and three license/notice files whose content differs only in line endings.
- The EXE was signed (Windows: Valid, CN=Scott Converse, Microsoft timestamp), then installed into a scratch directory: version 0.1.20, Whistle selftest, privacy guards, browser workspace HTTP 200 with version 0.1.20 and `cohere` listed as not installed, no overflow at 1280px or 336px, controlled shutdown, uninstall. The owner's Start Menu and desktop shortcuts were restored.
- All 15 uploaded assets matched the local files by size and SHA-256 before the release was made public.
- After publication, a clean virtual environment ran `python -m pip install "textflowkit[http,export,mcp] @ <release wheel URL>"`: version 0.1.20, fonts 0.1.6, `selftest` passed and a real PDF export was written. An install of the release wheel with the `cohere` extra passed the Nano selftest.
- The live site's v0.1.20 links returned HTTP 200; the response had no NEL or Report-To header and the page loads no analytics beacon.

Install lines across the docs now name the release wheel URL, because a bare `pip install textflowkit` would install 0.1.19 from PyPI.
