#!/usr/bin/env python3
"""Keep Tunebox's launcher files in step with the player page.

    python3 tools/site.py                       write web/version.json for web/index.html
    python3 tools/site.py --check               exit 1 when web/version.json is out of date
    python3 tools/site.py --verify https://...  check that a deployed site serves this checkout
    python3 tools/site.py --server https://...  also write dist/tunebox-launcher.html for that address

The launcher asks <server>/version.json which version is newest, downloads <server>/ only when it
changed, checks its size and SHA-256, keeps a copy for offline use and starts it.
See docs/LAUNCHER.md. Needs only Python 3.8 or newer.
"""
import argparse
import hashlib
import html
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request
from urllib.parse import urlsplit

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLAYER = ROOT / "web" / "index.html"
LAUNCHER = ROOT / "web" / "launcher.html"
MANIFEST = ROOT / "web" / "version.json"
STAMPED = ROOT / "dist" / "tunebox-launcher.html"
BLANK = '<meta name="tunebox-server" content="">'
LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1"}


def expected_manifest():
    data = PLAYER.read_bytes()
    found = re.search(rb"const VERSION = '([0-9A-Za-z.+-]{1,32})'", data)
    if not found:
        sys.exit("web/index.html has no line like: const VERSION = '1.2.3';")
    info = {
        "version": found.group(1).decode("ascii"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "size": len(data),
    }
    return json.dumps(info, indent=2) + "\n"


def server_address(raw):
    """The launcher runs whatever this address serves, so it must be https (localhost may use http)."""
    parts = urlsplit(raw)
    local = parts.hostname in LOCAL_HOSTS
    if parts.scheme != "https" and not (parts.scheme == "http" and local):
        sys.exit("the address must be an https:// address (http:// is only allowed for localhost)")
    if not parts.hostname or parts.username or parts.password or parts.query or parts.fragment:
        sys.exit("the address must be a plain one such as https://tunebox.example.com or https://example.com/tunebox")
    if re.search(r"[\s\"'<>&\\]", raw):
        sys.exit("the address contains characters that do not belong in an address")
    return raw.rstrip("/")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def fetch(url):
    request = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (compatible; site-check)",
        "Cache-Control": "no-cache",
    })
    with urllib.request.urlopen(request, timeout=30) as reply:
        return reply.read(), reply.headers


def verify(raw):
    """Check that a deployed site serves this checkout's player, and lets other pages read it."""
    base = server_address(raw)
    want = json.loads(expected_manifest())
    stamp = "?t=%d" % time.time()
    good = True
    cors_missing = False

    def report(passed, text):
        nonlocal good
        good = good and passed
        print(("  ok    " if passed else "  FAIL  ") + text)

    print("Checking %s against web/ in this checkout" % base)
    answers = {}
    for name, path in (("version.json", "/version.json"), ("the player at /", "/")):
        try:
            answers[name] = fetch(base + path + stamp)
        except urllib.error.HTTPError as e:
            report(False, "%s: the server answered %d" % (name, e.code))
        except (urllib.error.URLError, OSError) as e:
            report(False, "%s: could not be fetched (%s)" % (name, getattr(e, "reason", e)))

    if "version.json" in answers:
        try:
            info = json.loads(answers["version.json"][0])
        except ValueError:
            info = None
        if info == want:
            report(True, "version.json is the same as web/version.json (Tunebox %s)" % want["version"])
        else:
            report(False, "version.json is not the one in this checkout (is the latest commit deployed?)")
    if "the player at /" in answers:
        body = answers["the player at /"][0]
        same = len(body) == want["size"] and hashlib.sha256(body).hexdigest() == want["sha256"]
        if same:
            report(True, "the player at / is byte for byte web/index.html")
        elif len(body) == want["size"]:
            report(False, "the player at / is not web/index.html (same size, different content)")
        else:
            report(False, "the player at / is not web/index.html (%d bytes came back, %d expected)" % (len(body), want["size"]))
    for name, (_, headers) in answers.items():
        value = headers.get("Access-Control-Allow-Origin")
        report(value == "*", "%s sends Access-Control-Allow-Origin: %s" % (name, value or "(missing)"))
        cors_missing = cors_missing or value != "*"

    if cors_missing:
        print("\nWithout that header, a launcher opened from a file or from another site cannot read the server."
              "\nA launcher served from this same site still works.")
    if good and answers:
        print("\nAll good. Next: python3 tools/site.py --server %s" % base)
    return good and bool(answers)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="only check that web/version.json is current")
    ap.add_argument("--verify", metavar="URL", help="check that the site at URL serves this checkout's player")
    ap.add_argument("--server", metavar="URL", help="write dist/tunebox-launcher.html that loads from URL")
    args = ap.parse_args()

    if args.verify:
        sys.exit(0 if verify(args.verify) else 1)

    want = expected_manifest()
    if args.check:
        have = MANIFEST.read_text(encoding="utf-8") if MANIFEST.exists() else ""
        if have != want:
            sys.exit("web/version.json is out of date. Run: python3 tools/site.py   and commit the result.")
        print("web/version.json is current")
        return

    write(MANIFEST, want)
    info = json.loads(want)
    print("web/version.json: Tunebox %s, %d bytes, sha256 %s" % (info["version"], info["size"], info["sha256"][:12] + "..."))

    if args.server:
        address = server_address(args.server)
        text = LAUNCHER.read_text(encoding="utf-8")
        if text.count(BLANK) != 1:
            sys.exit("web/launcher.html must contain exactly one: " + BLANK)
        stamped = '<meta name="tunebox-server" content="%s">' % html.escape(address, quote=True)
        write(STAMPED, text.replace(BLANK, stamped))
        print("dist/tunebox-launcher.html: loads Tunebox from %s" % address)


if __name__ == "__main__":
    main()
