# Tunebox

[![Android build](https://github.com/artogrulx/tunebox/actions/workflows/android.yml/badge.svg)](https://github.com/artogrulx/tunebox/actions/workflows/android.yml)
[![Latest release](https://img.shields.io/github/v/release/artogrulx/tunebox)](https://github.com/artogrulx/tunebox/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Tunebox is a music player for your own songs, for free music, and for live radio. It runs as a web page and as an Android app. You do not need an account anywhere to use it.

- **Your files:** add songs from your device. They play as they are, with no re-encoding.
- **Free music, no sign-up:** browse by genre or search the [Internet Archive](https://archive.org), [Audius](https://audius.co), [Wikimedia Commons](https://commons.wikimedia.org) and the [Library of Congress](https://www.loc.gov/collections/national-jukebox/) National Jukebox. Each song shows its artist and license. Albums open as a list of songs.
- **Radio:** live stations from the [Radio Browser](https://www.radio-browser.info) directory.
- **Library:** playlists, search, shuffle, repeat, and a play-next queue. Saved online songs stay in your library.
- **A look that fits:** dark or light, five accent colors, a full-screen player with your queue, and a layout made for phones as well as for a big screen.
- **No content filter:** Tunebox does not hide or censor songs, titles, or lyrics. You can hide a song, album or station yourself.
- **Private:** your files are not uploaded anywhere. Your library lives in the browser or app on your device.

## Install

### Android

1. Open the [latest release](https://github.com/artogrulx/tunebox/releases/latest).
2. Download `Tunebox-<version>.apk`. Check it against `SHA256SUMS.txt` if you like.
3. Allow installs from your browser or file manager, then open the APK.

Android 8.0 or newer is required.

### Web

Open [`web/index.html`](web/index.html) in Chrome, Edge, or Firefox. No server is needed.

To always start the newest version from a server you host, use the launcher: a small page that fetches the latest player, checks it, keeps a copy for offline use and starts it. See [docs/LAUNCHER.md](docs/LAUNCHER.md).

## Using Tunebox

- **Add music:** tap **+ Add music** (on a phone, the round **+** button) and pick songs. On a computer you can also pick a whole folder.
- **Quick actions:** the round **+** button above the player bar opens a small pop-up: add songs or a folder, start a playlist, browse free music or listen to radio.
- **Abilities:** press `Ctrl+K` (`⌘K` on a Mac), or choose **All abilities** in the **+** pop-up, and type: `sleep 30`, `speed 1.5`, `skip 45`, a song, an artist, a genre. **Make your own ability** combines what to play, the order, speed, volume, repeat and a sleep timer, and you can name it to keep it. Speed and the sleep timer last until you close Tunebox.
- **Full player:** tap the player bar (or the arrow at its right end) to open the big cover and the **Up next** queue. Tap a song in the queue to jump to it. On Android, Back closes it.
- **Look:** **Settings** has Dark, Light and Match device, and five accent colors.
- **Keyboard:** `/` jumps to search, Enter or Space plays the focused song, and Escape closes a menu or the full player.
- **Your songs stay:** songs you add are copied into this browser's own storage on your device, so they are still there next time and play at once, with their covers. **Settings** has a **Keep my songs** switch, shows the space used, and has **Free up space**. If the browser clears its storage when the device runs low, Tunebox says so and asks you to add those songs again. Songs you saved from Discover always stay.
- **Discover:** pick a genre, or type a song, artist or album. Choose one source or all of them. Press the dots on a song to save it to your library, see its credits, or hide it. An album (Internet Archive) opens as a list, with **Play**, **Shuffle** and **Save all**.
- **Radio:** pick a genre or search a station name. Stations are live, so there is no seeking or skipping ahead. Starting a station tells the Radio Browser directory about one play, as it asks apps to do.
- **Credits:** **Credits and license** in the song menu shows the source, the creator and the license, with a credit line you can copy.
- **Non-commercial songs:** many Creative Commons songs forbid commercial use. Tunebox has no ads and sells nothing, so it includes them. **Settings** has a switch to hide them.
- **Jamendo (optional):** Jamendo needs a free client ID. Create one at [developer.jamendo.com](https://developer.jamendo.com), then paste it in **Settings**. It is stored only on your device.
- **Stream quality:** **Best** plays lossless FLAC from the Internet Archive when it exists. **Smaller** plays 128 kbps MP3 to save mobile data.

## Licenses and credit

Songs from Discover are licensed by their creators under the terms shown on each song. Keep the license and credit the artist when you share a song. Some licenses (for example CC BY-NC) do not allow commercial use. Tunebox is free and does not sell music.

Tunebox lists Internet Archive songs only when their license link is Creative Commons or public domain. The Archive shows the license the uploader declared and does not check it. Library of Congress recordings are from 1922 or earlier. Live radio is tolerated rather than licensed: streams play straight from the station, and stations from operators that do not allow third-party players are left out. If you think a song is listed incorrectly, tell the source site.

Where each source comes from, what it filters, and which services were left out and why, is in [docs/SOURCES.md](docs/SOURCES.md).

## Privacy

Tunebox has no server and no analytics. Your device asks each source directly, so a source sees your IP address, as any website would. Tunebox adds no account, app name or tracking to those requests (your browser still sends its usual headers). The only identifier is the optional Jamendo client ID, if you add one. Your library, your settings and the songs you add stay on your device, in the browser's own storage. Nothing is uploaded. The optional launcher asks only the server you point it at, with no cookies and no referrer.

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
web/              the player (one HTML file, no build step), the launcher and its version file
android/          Android app (Java WebView wrapper)
tools/            site.py: the launcher's version file, a deploy check, and the launcher maker
render.yaml       Render Blueprint that publishes web/ as a static site for the launcher
docs/             notes on the music sources and on the launcher
.github/          issue forms, pull request template, CI workflow
```

## Contributing

Bug reports, ideas, and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Security issues go through the private process in [SECURITY.md](SECURITY.md).

Planned work lives in the [issues](https://github.com/artogrulx/tunebox/issues) and [milestones](https://github.com/artogrulx/tunebox/milestones).

## License

[MIT](LICENSE). The music you find through Tunebox is not covered by this license. Each song has its own license.
