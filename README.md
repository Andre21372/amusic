# AMusic

<img src="assets/amusic-icon.svg" alt="AMusic Audio A icon" width="120" height="120">

**An unofficial Apple Music desktop client for Linux and Windows.**

AMusic is an independent, open-source desktop application that brings Apple Music to the desktop using Apple's existing web player. It focuses on reliable playback, native desktop integration and a clean, familiar experience, with a distinct AMusic name, icon and startup screen. AMusic is not affiliated with or endorsed by Apple.

## Features

- Apple Music and Apple Music Classical in a dedicated desktop window.
- Native Apple Music styling by default, with eight additional colour themes and support for custom themes.
- Playback controls, media keys, desktop notifications and system tray integration.
- Linux MPRIS integration, using the AMusic identity: `org.mpris.MediaPlayer2.amusic`.
- Optional Discord Rich Presence and Last.fm scrobbling.
- Localised interface, configurable start page, zoom and navigation controls.
- Separate AMusic application identity and configuration.

## Platforms and development status

AMusic 1.3.5 is currently being tested. The Linux AMD64 DEB test package has been successfully installed on Zorin OS, including Apple Music sign-in and initial operation. Linux ARM64 and Windows builds have also completed; their runtime behaviour has not yet been validated.

Experimental macOS builds for Intel and Apple Silicon are produced separately when GitHub-hosted runners are available. They are test packages only; playback, production VMP signing and notarisation have not been validated. They do not form part of the supported Linux and Windows release.

Linux playback does not currently support lossless Apple Music streaming. An Apple Music subscription is required for full streaming access.

The AMusic implementation is on the [development branch](https://github.com/Andre21372/amusic/tree/feature/amusic-branding). The main branch still contains the original codebase pending integration.

## Download and installation

Official AMusic releases will be available from [GitHub Releases](https://github.com/Andre21372/amusic/releases) after validation. Until then, test packages are available through the relevant [GitHub Actions builds](https://github.com/Andre21372/amusic/actions), subject to artifact retention and access.

For Debian and Ubuntu-based distributions, including Zorin OS, download the appropriate AMusic DEB package and install it from the download directory:

```bash
sudo apt install ./AMusic-1.3.5-linux-amd64.deb
```

Then launch AMusic from the applications menu under Sound & Video, or run `amusic` in a terminal. The filename above is for the AMD64 test build.

## Feedback and documentation

Use [GitHub Issues](https://github.com/Andre21372/amusic/issues) if issue reporting is enabled, or the repository's available collaboration features, to report AMusic problems. See the [AMusic documentation](wiki/Home.md) for configuration, controls and development. The original project's [documentation](https://github.com/wimpysworld/sidra/wiki) remains a reference for inherited functionality.

## License and attribution

AMusic is maintained by **André Scheermeijer**. AMusic is derived from [Sidra](https://github.com/wimpysworld/sidra), created by Martin Wimpress and contributors. The original source history, copyright and contributor attribution are retained.

Licensed under the [Blue Oak Model License 1.0.0](LICENSE).
