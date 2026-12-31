# AMusic roadmap

## Phase 1 — Working foundation

- Completed: application base, Apple Music web playback and Linux desktop controls.

## Phase 2 — Independent project identity

- Completed: AMusic branding, identity, system-tray sources, packaging metadata, translated subtitle, attribution, documentation and obsolete upstream artwork cleanup.
- Outstanding: an original English-language screenshot and independent Discord application registration.

## Phase 3 — Stability and regression validation

- Build #10 (commit `fa7e96e`, 30 December 2026): 2,204 unit tests passed, zero failed, one skipped; configuration and lint checks passed.
- Linux AMD64, Linux ARM64 and Windows AMD64 packages built successfully. macOS was cancelled because no hosted runner was acquired; the aggregate Sentinel job failed. macOS is an experimental platform, not part of the supported Linux/Windows release matrix.
- The maintainer installed the AMD64 DEB on Zorin OS and reported the new build appears to work. All six practical checks passed on build #9. Detailed repeat checks on build #10 and runtime checks on ARM64 and Windows have not been independently recorded.
- Initial load of a new track in AMusic and Firefox took approximately the same time in the maintainer's informal comparison. The delay is not proven to originate in AMusic. No playback changes were made.

## Phase 4 — First public GitHub release

See [release checklist](RELEASE-CHECKLIST.md). Do not publish until the release conditions are satisfied.

A separate experimental macOS workflow builds Intel (x64) and Apple Silicon (arm64) test DMG/ZIP packages without production VMP signing or official publication. It does not gate Linux/Windows releases. Runtime playback, signing and notarisation remain unvalidated.

## Phase 5 — Features and improvements

- Mini-player.
- Automatic light and dark mode.
- Option to disable the splash screen.
- Optional automatic launch on login, with a separate option to start minimised in the system tray; both off by default, Linux and Windows, no automatic music playback.
- Improved Linux desktop integration.
- Export and import preferences.
- Investigate initial track load latency with controlled comparison to Apple's web player; preserve playback and DRM architecture.
- Independent Discord identity, original screenshots and documentation.
- Permanent, independently validated downloads through GitHub Releases.
