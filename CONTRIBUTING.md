# Contributing to Tunebox

Thanks for helping. Small, focused changes are easiest to review.

## Before you start

- Search [open issues](https://github.com/artogrulx/tunebox/issues) to see if the idea or bug is already tracked.
- For a larger change, open an issue first so we can agree on the approach.
- Ideas and questions that are not bugs belong in [Discussions](https://github.com/artogrulx/tunebox/discussions).

## Development

The player is one file, [`web/index.html`](web/index.html). There is no build step. Open it in a browser, or serve the folder with any static file server.

The Android app is a WebView wrapper in [`android/`](android/). To build it:

```bash
cd android
./gradlew assembleDebug
```

You need JDK 17 and the Android SDK (platform 35, build-tools 35.0.0). Set `sdk.dir` in `android/local.properties` or the `ANDROID_HOME` variable.

## Guidelines

- Keep the player working without a build step. Prefer plain HTML, CSS, and JavaScript.
- Test the web player in a desktop browser and at phone width (under 760 px).
- Do not add libraries that send listening data to third parties.
- Do not commit API keys, signing keys, or keystores. The `.gitignore` covers the usual files; check `git status` before you commit.
- Music that is not openly licensed must not be added, linked to, or downloaded by Tunebox. Pull requests that do this will be closed.

## Pull requests

1. Fork the repository and create a branch from `main`.
2. Make your change. Keep unrelated edits out of the pull request.
3. Fill in the pull request template.
4. Make sure the **Android build** check passes.

Commit messages should say what changed and why, in the present tense (for example, "Add Settings link to Discover").

## Releases

Maintainers tag a release as `vMAJOR.MINOR.PATCH`. The release workflow builds the APK, signs it, and attaches it with checksums to a GitHub release. Update [CHANGELOG.md](CHANGELOG.md) in the same pull request.
