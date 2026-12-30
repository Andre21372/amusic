# Privacy Policy - Discord Rich Presence

This policy covers AMusic's Discord Rich Presence feature only. The inherited Discord application registration and its assets have not yet been replaced.

## What the feature does

AMusic reads track metadata from Apple Music on your device and sends it to the Discord desktop client via a local socket (IPC) on your computer.

## What is shared with Discord

When the feature is active, AMusic passes the following to your local Discord client:

- Song title
- Artist name
- Album name
- Album artwork URL
- A link to the track on Apple Music, shown as a button
- Which service you are playing, Apple Music or Apple Music Classical, in that button's label
- Start and end times for the current track while it plays, which Discord shows as a progress bar

## What AMusic does not collect or store

This feature collects and stores nothing, and needs no account. AMusic sends the data above to the Discord client on your computer over a local socket, and nowhere else. Discord then shows your activity to other Discord users, so the data does leave your machine through Discord itself. AMusic has no server, no analytics, and no telemetry.

Other AMusic features can send data off your machine once you switch them on. Last.fm scrobbling is opt-in and sends your listening to Last.fm; see [`LASTFM-PRIVACY.md`](LASTFM-PRIVACY.md).

## Discord's privacy policy

Once Discord receives presence data, Discord's own practices apply. See [Discord's Privacy Policy](https://discord.com/privacy) for details.

## Changes to this policy

This policy may be updated. All changes will appear in the [AMusic repository](https://github.com/Andre21372/amusic).

## Contact

Report concerns or questions at [github.com/Andre21372/amusic/issues](https://github.com/Andre21372/amusic/issues).
