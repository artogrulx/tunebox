# Changelog

All notable changes to Tunebox are listed here. The project follows [Semantic Versioning](https://semver.org).

## [1.1.0] - Unreleased

More music with no sign-up for any of it, and a new look.

### Added
- A new look, made again from scratch: dark ink with an amber accent, a floating player bar, a cover for every song (when a song has none, Tunebox makes a color from its title), and playlists shown as a 2 by 2 mosaic of their covers.
- A full-screen player with a big cover, all the controls and an **Up next** queue. Tap a song in the queue to jump to it.
- Light and dark themes, or follow the device, and five accent colors. They are in **Settings**, under Appearance.
- Phones get a bottom bar, a mini player, and menus and dialogs that slide up from the bottom. In the Android app, Back first closes a dialog or the full player, or goes to the previous screen, and only then leaves the app.
- A round **+** button above the player bar that opens a quick pop-up: Add songs, Add a folder (computers only), New playlist, Browse free music and Listen to radio. It steps aside while you scroll or type. On phones the pop-up slides up from the bottom and the top bar no longer has its own **+**. It works from the keyboard too: Enter opens it, the arrow keys move, Escape closes it.
- Songs you add now stay after you close Tunebox. Each file is copied into the browser's own storage (IndexedDB), together with its cover (shrunk to 512 pixels), so the song plays at once next time with no need to add it again. Cookies could not do this: they hold about 4 KB each and are sent with every page request. In **Settings**, **Keep my songs** turns it off, shows the space used and has **Free up space**. Tunebox stops before the browser's storage allowance runs out, says when a song did not fit, and asks for a file again if the browser has cleared it.
- **Abilities**: press `Ctrl+K` (`⌘K` on a Mac), or choose **All abilities** in the **+** pop-up or in **Settings**, and type what you want to do. It finds ready-made abilities (play, queue, shuffle, repeat, mute, themes, accent colors, go to a page), numbers you type (`sleep 30`, `speed 1.5`, `volume 40`, `skip 45`), your own songs, playlists, artists and albums, and free music and radio by genre. New with it: a **sleep timer** (in minutes, or after the song), **playback speed** from 0.25× to 3×, skipping by seconds, and queue tools (clear, shuffle, reverse). **Make your own ability** combines what to play (your library, a playlist, an artist, an album, a file type, a length, or when it was added), the order, how many songs, speed, volume, repeat and a sleep timer, and a name keeps it. The count the launcher shows (millions) is mostly the number of combinations the builder can make, and the launcher says how it is made up. Speed and the sleep timer last until Tunebox is closed.
- A heart on every online song, in search results, radio and albums, to save it to your library in one tap.
- Placeholders that show the shape of the list while a source answers, and an equalizer on the song that is playing. The browser tab shows the song title.
- Keyboard: `/` jumps to search, Enter or Space plays the focused song, Escape closes a menu or the full player. Dialogs keep focus inside them.
- A new app icon (themed on Android 13 and newer) and a launcher page that match the new look.
- Discover now also searches Audius, Wikimedia Commons and the Library of Congress National Jukebox (recordings from 1922 or earlier), next to the Internet Archive. None of them needs an account or a key.
- Genre chips, and browsing a genre without typing a search.
- Radio tab: live stations from the Radio Browser directory. Only working https streams are listed, and operators that do not allow third-party players are left out.
- Internet Archive albums open as a list of songs, with Play, Shuffle and Save all.
- Credits and license for every online song, with a credit line you can copy.
- Setting to hide non-commercial songs (CC BY-NC and similar), including in your saved library.
- Hide a song, album or station from your lists. Settings can bring hidden items back.
- Notes on every source and on the services that were left out: [docs/SOURCES.md](docs/SOURCES.md).
- Launcher (`web/launcher.html`): a small page that fetches the newest Tunebox from a server you host, checks its size and SHA-256, keeps a copy for offline use and starts it. `tools/site.py` writes the version file, checks a deployed site and makes a launcher for your address. `render.yaml` publishes `web/` as a Render static site. See [docs/LAUNCHER.md](docs/LAUNCHER.md).

### Changed
- Internet Archive results come only from the netlabels, Jamendo, Free Music Archive and community collections, and only when the license link is Creative Commons or public domain.
- Audius songs ask for a fresh stream link each time, and carry on from the same place if the link stops working.
- Sources are asked politely: answers are cached, busy sources get a short wait, and a source that keeps failing is paused. A message says which source did not answer.
- Jamendo is optional and works as before with your own client ID.
- Online audio must use https. Anything else is refused with a message.
- The whole player page was redesigned. Every feature is still there, in the same single file with no build step and no network fonts.
- Songs added with an earlier version still need their file added once more. After that they are kept.
- The library is also saved when the page goes to the background, not only when it closes, because phones often close a page without telling it.
- Android app version 1.1.0 (version code 2).

### Fixed
- Internet Archive albums played only their first file. Every file is now its own song.

## [1.0.0] - 2026-12-16

First release.

### Added
- Web player and Android app built from the same `web/index.html`.
- Play your own songs (MP3, M4A, AAC, FLAC, WAV, OGG, Opus) at original quality.
- Tags (title, artist, album, cover art) read from the file; the file name is used when tags are missing.
- Library, search, playlists, queue, shuffle, repeat, and keyboard shortcuts.
- Discover: search the Internet Archive and Jamendo for openly licensed music. Each song shows its license and artist.
- Save online songs to the library; they keep working after a reload.
- Stream quality setting (Best or Smaller).
- Settings for the Jamendo client ID and for erasing the library.
- Lock-screen controls in browsers that support the Media Session API.
