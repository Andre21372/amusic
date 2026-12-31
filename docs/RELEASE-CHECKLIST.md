# First AMusic release checklist

Proposed version: 1.3.5 (independent project release, inherited version numbering). Release type and mark-as-latest decision remain with the maintainer.

## Before integration

- [x] Development branch contains AMusic branding and upstream attribution.
- [x] Build #10: lint, configuration and 2,204 tests passed; one test skipped.
- [x] Linux AMD64, ARM64 and Windows AMD64 packages built.
- [x] AMD64 test archive digest matched GitHub; DEB package, version, architecture and maintainer were checked.
- [x] Maintainer reported build #10 appears to work on Zorin OS.
- [ ] Repeat and record startup, authentication/session persistence, playback and native controls, tray, desktop menu and About on the release candidate.
- [ ] Record real ARM64 and Windows tests before claiming runtime support; if unavailable, label any preview artifacts explicitly as untested and review the release scope with the maintainer.
- [ ] Reconcile the two documentation commits on main with the development branch and review any conflicts. Do not overwrite another branch's changes.
- [ ] Run updated CI with the Linux/Windows matrix. Validate the final integrated commit, not only build #10.

## Release-specific conditions

- [ ] Confirm the release scope, version and stage (preview or stable) with the maintainer before creating a tag.
- [ ] Verify independent Last.fm API credentials for the existing tag build gate (`SIDRA_LASTFM_API_KEY`, `SIDRA_LASTFM_API_SECRET`), or agree a separately reviewed release policy for optional Last.fm support.
- [ ] Verify independent CastLabs EVS credentials (`EVS_ACCOUNT_NAME`, `EVS_PASSWD`) for production VMP signing on Windows. Do not bypass signing requirements or reuse upstream credentials. Test streaming in the resulting Windows build.
- [ ] Verify the GitHub release environment and its tag access policy. Never commit secrets.
- [ ] Create a draft GitHub release via validated tag build only after those prerequisites are met; verify artifact filenames, SHA256 checksums, installation instructions and update manifests. Keep it private until explicitly approved for publication.
- [ ] Clearly document unsigned package / code-signing status where applicable and list known limitations (including Linux lossless streaming and unavailable independent Discord registration).
- [ ] Review the release notes and confirm correct repository and copyright attribution.
- [ ] Publish only GitHub assets initially. Snap Store publication, Nix automation and website publication are independent future tasks, not automatic effects of the first release.

## Build evidence

[Build #10](https://github.com/Andre21372/amusic/actions/runs/52761418483) — Linux AMD64/ARM64 and Windows AMD64 successful. Aggregate workflow not successful because the macOS runner was unavailable and Sentinel flagged it. No formal release was published.
