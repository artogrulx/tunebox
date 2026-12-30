# Contributing to Tunebox

Thanks for helping. Small, focused changes are easiest to review.

## Before you start

- Search [open issues](https://github.com/artogrulx/tunebox/issues) to see if the idea or bug is already tracked.
- For a larger change, open an issue first so we can agree on the approach.
- Ideas and questions that are not bugs belong in [Discussions](https://github.com/artogrulx/tunebox/discussions).

## Development

The player is one file, [`web/index.html`](web/index.html). There is no build step. Open it in a browser, or serve the folder with any static file server.

After you change `web/index.html`, run `python3 tools/site.py` and commit the updated `web/version.json`. The launcher uses it to tell whether a new version is out, and the **Android build** check fails when it is out of date. See [docs/LAUNCHER.md](docs/LAUNCHER.md).

The Android app is a WebView wrapper in [`android/`](android/). To build it:

```bash
cd android
./gradlew assembleDebug
```

You need JDK 17 and the Android SDK (platform 35, build-tools 35.0.0). Set `sdk.dir` in `android/local.properties` or the `ANDROID_HOME` variable.

## Guidelines

- Keep the player working without a build step. Prefer plain HTML, CSS, and JavaScript.
- Test the web player in a desktop browser and at phone width (under 760 px), in the dark and the light theme.
- The Android app shows the page in the phone's own WebView, which can be old (the test phone runs Chrome 85). Avoid newer CSS and JavaScript unless you add a fallback. Things that need one include `inset`, `aspect-ratio`, `:focus-visible`, `:is()`, `dvh`, `Array.prototype.at` and `replaceAll`.
- No fonts or images from the network: the page uses the system font and draws its icons and covers itself, so it works offline and tells no one that you opened it.
- The page has two inline scripts: a tiny one in `<head>` that sets the theme before the first paint, and the player. The **Android build** check parses both.
- The library list is in `localStorage` (`tunebox.v1`; a song whose file is stored has `kept: true`). The song files and covers are in IndexedDB (`tunebox-songs`, stores `files` and `covers`, keyed by the song's key). The page saves the library when it is hidden or closed, so to seed test data open another page on the same origin (for example `version.json`) and write `tunebox.v1` there, not from the player itself. Saved abilities are in `tunebox.abilities`.
- Do not add libraries that send listening data to third parties.
- Do not commit API keys, signing keys, or keystores. The `.gitignore` covers the usual files; check `git status` before you commit.
- Music that is not openly licensed must not be added, linked to, or downloaded by Tunebox. Pull requests that do this will be closed. Live radio is the one exception: streams play straight from the station and are never recorded or changed.

## Adding a music source

A source must work without a sign-up or a key, over https, from a browser (it must send CORS headers). Before opening a pull request:

- Show the creator and the license of every song, and link to the source page.
- Skip anything whose license you cannot read from the source's own data.
- Be gentle: reuse the cache and back-off in `getJSON`, and space out calls if the source asks for it.
- Test it on a phone-sized screen, and on an old Android WebView if you can.
- Add it to [docs/SOURCES.md](docs/SOURCES.md), with anything you could not confirm.

## Pull requests

1. Fork the repository and create a branch from `main`.
2. Make your change. Keep unrelated edits out of the pull request.
3. Fill in the pull request template.
4. Make sure the **Android build** check passes.

Commit messages should say what changed and why, in the present tense (for example, "Add Settings link to Discover").

## Releases

Maintainers tag a release as `vMAJOR.MINOR.PATCH`. The release workflow builds the APK, signs it, and attaches it with checksums to a GitHub release. Update [CHANGELOG.md](CHANGELOG.md) in the same pull request.
