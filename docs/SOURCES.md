# Sources

Tunebox asks every source directly from your device. There is no Tunebox server in between, no account, and no API key. The one exception is the optional Jamendo client ID, which you add yourself.

Each online song shows its source, its creator and its license in the song list. **Credits and license** in the song menu gives the links and a credit line you can copy.

The notes below come from live requests made between 20 and 23 December 2026, from a desktop browser. Services change. If one stops working or changes its terms, please open an issue.

## Included

### Internet Archive

- **What:** music from the `netlabels`, `jamendo-albums`, `freemusicarchive` and `opensource_audio` collections, in every genre and mostly from independent artists.
- **How:** the public search and metadata endpoints. Audio plays from `archive.org/download/`.
- **License rule:** an item is listed only if its license link starts with `creativecommons.org/licenses/` or `creativecommons.org/publicdomain/`. Items without a license link are never listed.
- **Albums:** a search result is an album. Opening it lists its audio files in track order (one format per track, up to 300 files). Saving an album saves each song.
- **Caveat:** the Archive shows the license the uploader declared and does not check it. Its terms do not say whether third-party players are allowed. Its developer pages invite integration, but we have not asked it.

### Audius

- **What:** current independent artists in 16 genres.
- **How:** the public API. Without a search it lists trending songs for the genre.
- **License:** Audius Open Music License, shown with a link to its text. Songs that are not streamable, are gated, deleted or unlisted are skipped.
- **Stream links:** the stream address is asked for again every time a song starts. If a link stops working, Tunebox asks for a new one and carries on from the same place.
- **Caveat:** we did not read the Audius API terms in full. Tunebox sends no `app_name`.

### Wikimedia Commons

- **What:** recordings under free licenses, mostly classical, folk, historic and some modern genres.
- **How:** the MediaWiki search for audio files, by genre category (`Audio files of jazz music` and so on). Calls are spaced out.
- **License:** read from each file's own description (CC BY, CC BY-SA, CC0, public domain and similar). The credit line uses the file's author text with the HTML removed.
- **Not listed:** MIDI files, and clips under 20 seconds when you browse by genre.
- **Gaps:** Commons has no category for metal, punk, R&B or ambient, so those genres return nothing from this source.

### Library of Congress National Jukebox

- **What:** historic recordings published in 1922 or earlier, which are public domain in the United States.
- **How:** the loc.gov JSON search. Calls are spaced about three seconds apart, and Tunebox pauses this source for a few minutes if it answers "too many requests".
- **Caveat:** public domain in the United States does not mean public domain everywhere.

### Radio

- **What:** live stations from the [Radio Browser](https://www.radio-browser.info) directory.
- **How:** Tunebox asks the directory for stations by name or genre tag. It lists only stations that were working at the last check, stream over https, and do not use HLS (older Android WebViews cannot play it). When you start a station, Tunebox asks the directory for its current address, which also counts one play, as the directory asks apps to do.
- **Left out:** stations from operators that say third-party players are not allowed: SomaFM, laut.fm, Radio France (including FIP) and the BBC. The list is `RB_BLOCK` in [`web/index.html`](../web/index.html).
- **Pictures:** station icons are not loaded, because each one sits on the station's own server and a list would contact dozens of unrelated hosts.
- **Caveat:** radio is tolerated, not licensed. Streams play straight from the station to you. Tunebox does not record, restream or change them. There is no seeking, because the stream is live.

### Jamendo (optional)

- **What:** Creative Commons music.
- **How:** needs a free client ID from [developer.jamendo.com](https://developer.jamendo.com). It is stored on your device only and is not part of the repository or the app.
- **Why optional:** Jamendo's terms call the ID personal, so it cannot be shipped inside an app that many people install. Many Jamendo albums are also in the Internet Archive's Jamendo mirror, which needs no ID.

## How Tunebox behaves toward the sources

- Answers are cached for ten minutes, so going back to a search does not ask again.
- A source that is busy gets another try after a short wait. If it keeps failing, Tunebox stops asking it for a minute and says which source did not answer.
- Songs and streams must use https. An http address is refused, and the song is skipped with a message.
- Requests carry no custom headers, so the browser does not need a pre-check (CORS preflight), and Tunebox sends no app name or account (the browser's usual headers, such as Origin, still go). Add an `app_name` or similar only if you run your own build and want your traffic identified.
- Every link and cover picture that comes from a source is checked to be a plain web address before it is used.

## Non-commercial licenses

Many Internet Archive albums use a non-commercial license such as CC BY-NC. In a jazz search, most of the albums did. Tunebox has no ads and sells nothing, so it includes them by default. The licenses do not say plainly whether a free, ad-free player counts as non-commercial, so **Settings** has a switch to hide them. The switch applies to search results, albums, radio lists and your saved library. Saved songs stay stored and return when you switch it back. If you publish a build with ads or payments, switch them off by default.

## Left out on purpose

| Service | Why it is not in Tunebox |
|---|---|
| Spotify, Apple Music, Deezer, TIDAL, Amazon Music, Qobuz | Need an account, a secret key or a partner agreement, or allow playback only inside their own player. |
| Apple iTunes previews | 30-second clips. Apple's terms allow them only next to a store badge, as promotion, never as entertainment on their own. |
| YouTube | The player must stay visible and cannot play audio only. Search needs a key with a small daily quota. |
| SoundCloud, Mixcloud | Terms bar mixing with other services, or the API gives no audio. |
| Magnatune | The free audio has a spoken tag every 30 seconds. Clean files need a paid membership. |
| Funkwhale pods | Each server decides about anonymous listening. In a sample, most tracks had no license recorded. |
| Internet Archive Live Music Archive and Grateful Dead | Artists opt in, use is strictly non-commercial, and the Grateful Dead policy bars sites that carry advertising. |
| Internet Archive 78 rpm collections | No license data, and the rights position after the 2025 settlement is unclear. Only the Library of Congress items from 1922 and earlier are used. |
| Free Music Archive's own site, ccMixter | The Free Music Archive removed its API and bans hotlinking (its music is reached through the Internet Archive mirror instead). ccMixter sends no CORS header and refused audio requests in tests. |
| SomaFM, laut.fm, Radio France, BBC | Their terms do not allow third-party players. |

## Not confirmed yet

- Whether the Internet Archive accepts third-party players. We have not asked.
- Audius API terms (not read in full).
- Audius stream links expire. In desktop Chromium, seeking 5 and 17 minutes after a song started still worked, so we could not make a link expire. If one ever does, Tunebox asks for a new link and carries on from the same place. That recovery was tested by simulating the failure, not by a real expiry.
- Whether any source treats the shared Android WebView address (`appassets.androidplatform.net`) as one busy client.
- Audio formats beyond MP3, Ogg and FLAC on the oldest Android WebViews. The Galaxy J2 Pro (WebView 85) is the test device.
