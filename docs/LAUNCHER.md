# Launcher: always start the newest Tunebox

`web/launcher.html` is a small page you open instead of the player. It gets the newest player from a server you host, checks it, keeps a copy for offline use and starts it. You publish a new version once, and every launcher picks it up the next time it opens.

Tunebox has no server of its own, so this needs a place to fetch from: a static web host over https. This repository is ready for a Render static site (see below), and any other static host works too.

## What happens when it opens

1. It asks the server for `version.json`: the newest version, the size of the player and its SHA-256.
2. If it already holds that exact copy, it starts it. Nothing else is downloaded.
3. Otherwise it downloads the player, checks size and SHA-256, saves a copy in the browser (IndexedDB) and starts it.
4. If the server cannot be reached, answers badly or is slow (8 seconds), it starts the saved copy instead. A **Play saved version** button is on screen from the start, so you never have to wait. With no saved copy it shows what went wrong and a **Try again** button.

If the two files come from different caches for a moment after an update, the check fails once and the launcher asks again before giving up. A copy that fails the check is never saved or run.

The player takes over the launcher's tab. Your library and settings are stored under the launcher's address, as they would be if you opened the player there. A launcher opened from a different address has its own library.

## Files

| File | What it is |
| --- | --- |
| `web/launcher.html` | The launcher, with the server address left blank. |
| `web/version.json` | Version, size and SHA-256 of `web/index.html`. Made by `tools/site.py`, and kept current by the CI check. |
| `web/index.html` | The player. The server hands it out at its root address. |
| `render.yaml` | Render Blueprint: publishes `web/` as a static site and sends the header launchers need. |
| `tools/site.py` | Writes `version.json`, checks a deployed site, and makes a launcher with your server address filled in (`dist/`, not committed). Python 3 only, no packages. |

## Set it up on Render

The site is public: anyone with its address can open the player. Nothing in `web/` is secret, and your library never leaves your device. Render's docs say static sites are free to deploy.

1. **Get the files onto the branch Render will deploy** (usually `main`): `render.yaml`, `web/launcher.html` and `web/version.json` must be there.
2. **Create the site.** In the Render dashboard choose **New** > **Blueprint**, connect this repository (Render's Git access must include it, and it is private), pick the branch, and choose **Deploy Blueprint**.
3. **Copy the site's address** from the dashboard once the deploy has finished. It looks like `https://....onrender.com` and may not be exactly the `name` in `render.yaml` if that name was taken.
4. **Check it:**

   ```bash
   python3 tools/site.py --verify https://your-site.onrender.com
   ```

   This confirms the site serves the player and version file in your checkout, byte for byte, and that it sends `Access-Control-Allow-Origin: *`. If the header is missing, add it under the site's **Headers** settings in the dashboard (name `Access-Control-Allow-Origin`, value `*`). Until then, a launcher served from the site itself, `https://your-site.onrender.com/launcher.html`, still works.
5. **Make your launcher:**

   ```bash
   python3 tools/site.py --server https://your-site.onrender.com
   ```

   This writes `dist/tunebox-launcher.html`. Open it in a browser, or put it on a USB stick or phone. The address is stored inside that one file.

After that, each push to the linked branch deploys. If a push does not deploy, check Auto-Deploy in the site's settings.

## Set it up on another host

1. **Host the `web/` folder** over https, so that `index.html` is served at the site's root address and `version.json` next to it. Do not let the host rewrite the files (minifiers, injected analytics scripts): that changes the bytes and the SHA-256 check fails.
2. **Allow other pages to read it**, if the launcher will live somewhere other than that site (a file on your computer, a USB stick). The host must send `Access-Control-Allow-Origin: *` for `/` and `/version.json`. GitHub Pages already does. A launcher served from the same https site needs nothing: it uses its own folder as the address.
3. **Check it and make your launcher** with `tools/site.py --verify` and `--server`, as above.

## Publish a new version

1. Change `web/index.html` and raise `VERSION`.
2. Run `python3 tools/site.py`.
3. Commit both files and deploy (on Render: push).

Launchers get it the next time they open. The **Android build** check runs `python3 tools/site.py --check` and fails when `version.json` is out of date, because a stale file would make every new launcher refuse the download.

## Security and privacy

- **The launcher runs whatever the server sends.** The SHA-256 check catches damaged or incomplete downloads. It does not stop someone who controls the server, because they also control `version.json`. Protect the host account and the repository that deploys to it as you would the keys to an app.
- **The address is fixed in the file.** It is never read from the page's URL, so a link cannot point a launcher somewhere else. The launcher refuses anything but https (`http://localhost` is allowed for testing), and `tools/site.py` refuses to write anything else. Run `--verify` before `--server`: it only passes for a site that serves your own player.
- **No cookies, no referrer.** Each request carries only a timestamp (`?t=...`) so that caches do not answer in the server's place. The host sees your IP address and when you open the launcher, as any website would.
- **The Android app does not use the launcher.** It carries its own copy of the player and updates with the APK.

## If something goes wrong

| Message | Likely cause |
| --- | --- |
| "no server address yet" | An unstamped launcher opened from a file. Make one with `tools/site.py --server`, or host `launcher.html` next to the player. |
| "could not be reached ... may not allow this page" | No internet, or the host is missing the `Access-Control-Allow-Origin` header. A browser does not say which. `tools/site.py --verify` does. |
| "The version file on the server is not valid" | `version.json` is missing (many hosts answer with an HTML page), or was not made by `tools/site.py`. |
| "did not match its version file" | `version.json` and `index.html` are from different deploys, or a host or CDN rewrites or caches the player. Run `tools/site.py`, deploy both files and try again. |
| "The server answered 404" | The address is wrong, or the files are in a sub-folder the address does not include. |

On a phone, the easiest way is to open the hosted address of `launcher.html` and add it to the home screen. Browsers on Android treat local files in different ways.

## Checked, and not confirmed yet

Checked in Chromium against a local test server, with the launcher on a different address (so the cross-origin path was used): first start, an unchanged version (only `version.json` is requested), a new version, no server, an HTTP 503 answer, an HTML page in place of `version.json`, a version file with missing or absurd values, a corrupt, a truncated and an oversized download, a new `version.json` served with the old player once, a server that answers after 12 seconds, no saved copy plus each of those failures, **Try again**, **Play saved version** during a slow check, `navigator.onLine` false, an address that is not https, no address at all, and a launcher served by the site itself. The player then ran normally: Discover search and playback worked. `tools/site.py --verify` was run against the same test server with a good site, a missing header, a damaged player, a 503, an HTML page in place of `version.json`, a newer version and no server.

Not confirmed yet: that Render sends the header from `render.yaml` (`--verify` tells you after the first deploy), the dashboard steps above (they follow Render's documentation and were not run), opening a stamped launcher straight from a file (`file://`) in a desktop browser, and running it on an old Android WebView such as the one on the test phone. All are expected to work, but none was run.
