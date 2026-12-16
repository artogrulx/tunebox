# Tunebox

[![Android build](https://github.com/artogrulx/tunebox/actions/workflows/android.yml/badge.svg)](https://github.com/artogrulx/tunebox/actions/workflows/android.yml)
[![Latest release](https://img.shields.io/github/v/release/artogrulx/tunebox)](https://github.com/artogrulx/tunebox/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Tunebox is a music player for your own songs and for openly licensed music. It runs as a web page and as an Android app.

- **Your files:** add songs from your device. They play as they are, with no re-encoding.
- **Free music:** search the [Internet Archive](https://archive.org) and [Jamendo](https://www.jamendo.com) for Creative Commons and public-domain songs. Each song shows its artist and license.
- **Library:** playlists, search, shuffle, repeat, and a play-next queue. Saved online songs stay in your library.
- **No content filter:** Tunebox does not hide or censor songs, titles, or lyrics.
- **Private:** your files are not uploaded anywhere. Your library lives in the browser or app on your device.

## Install

### Android

1. Open the [latest release](https://github.com/artogrulx/tunebox/releases/latest).
2. Download `Tunebox-<version>.apk`. Check it against `SHA256SUMS.txt` if you like.
3. Allow installs from your browser or file manager, then open the APK.

Android 8.0 or newer is required.

### Web

Open [`web/index.html`](web/index.html) in Chrome, Edge, or Firefox. No server is needed.

## Using Tunebox

- **Add music:** tap **+ Add music** and pick songs. On a computer you can also pick a whole folder.
- **Browser reloads:** browsers do not keep audio files between visits. After a reload, add your local files again. Songs you saved from Discover keep working.
- **Discover:** search for free music. Press the dots on a song to save it to your library.
- **Jamendo:** Jamendo needs a free client ID. Create one at [developer.jamendo.com](https://developer.jamendo.com), then paste it in **Settings**. It is stored only on your device.
- **Stream quality:** **Best** plays lossless FLAC from the Internet Archive when it exists. **Smaller** plays 128 kbps MP3 to save mobile data.

## Licenses and credit

Songs from Discover are licensed by their creators under the terms shown on each song. Keep the license and credit the artist when you share a song. Some licenses (for example CC BY-NC) do not allow commercial use. Tunebox is free and does not sell music.

Tunebox only finds songs that the Internet Archive and Jamendo list as openly licensed. If you think a song is listed incorrectly, tell the source site.

## Build from source

Requirements: JDK 17 and the Android SDK (platform 35, build-tools 35.0.0).

```bash
cd android
./gradlew assembleDebug        # debug APK in app/build/outputs/apk/debug/
```

The build copies `web/index.html` into the app, so the web player and the app always match.

Release builds are signed with a key you provide through environment variables (`TUNEBOX_KEYSTORE_PATH`, `TUNEBOX_KEYSTORE_PASSWORD`, `TUNEBOX_KEY_ALIAS`, `TUNEBOX_KEY_PASSWORD`). Without them, the release build uses the debug key. Keep your release key safe. Android will not update an installed app that was signed with a different key.

## Project layout

```
web/              the player (one HTML file, no build step)
android/          Android app (Java WebView wrapper)
.github/          issue forms, pull request template, CI workflow
```

## Contributing

Bug reports, ideas, and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Security issues go through the private process in [SECURITY.md](SECURITY.md).

Planned work lives in the [issues](https://github.com/artogrulx/tunebox/issues) and [milestones](https://github.com/artogrulx/tunebox/milestones).

## License

[MIT](LICENSE). The music you find through Tunebox is not covered by this license. Each song has its own license.
