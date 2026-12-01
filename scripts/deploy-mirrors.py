"""Put the course on its free addresses besides GitHub Pages (owner, 1 Dec 2026: "Can you get a free doma for it loke
ece-bms.web.app or just ece.web.app or ece.pages.dev aomething nice. Use my cloidlare and firebase etc and see what free
names you can get"; docs/FEATURES.md, "Free web address(es)").

- https://ecelab.pages.dev: Cloudflare Pages project "ecelab", direct upload (no Git link, so no build minutes and no
  500-builds-a-month limit; the repo gets hundreds of commits a day). Free plan: unlimited requests and bandwidth.
- https://ecelab.web.app (and ecelab.firebaseapp.com), plus the project's default site https://ecelab-site.web.app:
  Firebase Hosting on the Google Cloud project ecelab-site, Spark plan, no billing account, so it can never charge
  (10 GB stored, 360 MB a day served; past that Firebase stops serving for the rest of the day). The project ID
  "ecelab" was taken in Google Cloud, the site name was not.

Both get the same files as https://anupamkhosla.github.io/ECE/: tutorial/ of origin/main (what is pushed, never
uncommitted work), without _template.html, plus a small 404.html the course has no copy of. The old /tutorial/...
redirect pages are left out: those addresses only ever existed on GitHub Pages. Every page uses relative links, so
the copies need nothing from github.io.

  python3 scripts/deploy-mirrors.py --setup          # once: Firebase on the project, its sites, the Pages project
  python3 scripts/deploy-mirrors.py                  # publish origin/main to all of them
  python3 scripts/deploy-mirrors.py --only firebase  # or --only pages

Uses the saved logins of whoever runs it: gcloud (Firebase Hosting's REST API, no key file) and Wrangler
(`npx wrangler`, Cloudflare's own CLI). Working folder: tmp/mirror-site (gitignored).
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import shutil
import subprocess
import sys
import tarfile
import threading
import time
import urllib.error
from concurrent.futures import ThreadPoolExecutor
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "tmp" / "mirror-site"
PROJECT = "ecelab-site"
FIREBASE_SITES = ["ecelab", "ecelab-site"]
PAGES_PROJECT = "ecelab"
API = "https://firebasehosting.googleapis.com/v1beta1"

# GitHub Pages lets browsers keep files for 10 minutes; the pages' ?v= cache versions assume the same.
CONFIG = {"headers": [{"glob": "**", "headers": {"Cache-Control": "public, max-age=600"}}]}

NOT_FOUND = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Page not found · ECE Workbench</title>
<style>body{font:17px/1.5 system-ui,sans-serif;max-width:36rem;margin:15vh auto;padding:0 1.25rem}a{color:inherit}</style>
</head>
<body>
<h1>Page not found</h1>
<p>This address has no page. <a href="/">Open the course</a> and use its chapter list or search.</p>
</body>
</html>
"""


def run(*cmd: str, cwd: Path | None = None) -> str:
    return subprocess.run(list(cmd), cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def build() -> str:
    """tutorial/ of origin/main into WORK; returns the commit."""
    run("git", "-C", str(ROOT), "fetch", "--quiet", "origin", "main")
    commit = run("git", "-C", str(ROOT), "rev-parse", "--short", "origin/main")
    archive = subprocess.run(["git", "-C", str(ROOT), "archive", "origin/main", "tutorial"], check=True, capture_output=True).stdout
    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        for member in tar.getmembers():
            if not member.isfile() or not member.name.startswith("tutorial/"):
                continue
            rel = member.name[len("tutorial/"):]
            if rel == "_template.html":
                continue
            out = WORK / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(tar.extractfile(member).read())
    if not (WORK / "404.html").exists():
        (WORK / "404.html").write_text(NOT_FOUND)
    if not (WORK / "index.html").exists():
        sys.exit("origin/main has no tutorial/index.html")
    return commit


_token = {"value": ""}
_token_lock = threading.Lock()


def refresh_token(stale: str = "") -> str:
    """gcloud hands out its cached access token, which may have only minutes left: on 1 Dec 2026 the first deploy
    (769 files, one at a time) got HTTP 401 part way. So a 401 fetches a new one (once per stale token)."""
    with _token_lock:
        if not _token["value"] or _token["value"] == stale:
            _token["value"] = run("gcloud", "auth", "print-access-token")
        return _token["value"]


def call(method: str, url: str, body=None, raw: bytes | None = None, missing_ok: bool = False) -> dict:
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    for attempt in range(2):
        tok = refresh_token()
        req = urllib.request.Request(url, data=data, method=method)
        req.add_header("Authorization", f"Bearer {tok}")
        req.add_header("X-Goog-User-Project", PROJECT)
        req.add_header("Content-Type", "application/octet-stream" if raw is not None else "application/json")
        try:
            with urllib.request.urlopen(req, timeout=120) as res:
                return json.loads(res.read().decode() or "{}")
        except urllib.error.HTTPError as e:
            if e.code == 401 and attempt == 0:
                refresh_token(stale=tok)
                continue
            # A project without Firebase answers 403 or 404 here, not "absent".
            if missing_ok and e.code in (403, 404):
                return {}
            raise SystemExit(f"{method} {url.split('?')[0]}: HTTP {e.code}: {e.read().decode()[:400]}")
    return {}


def setup() -> None:
    """Adds Firebase to the Google Cloud project (that also makes its default site), the extra site, and the Pages
    project. The Google Cloud project was made with `gcloud projects create ecelab-site` (no billing account)."""
    project = call("GET", f"https://firebase.googleapis.com/v1beta1/projects/{PROJECT}", tok=tok, missing_ok=True)
    if not project.get("projectId"):
        op = call("POST", f"https://firebase.googleapis.com/v1beta1/projects/{PROJECT}:addFirebase", {})
        for _ in range(40):
            state = call("GET", f"https://firebase.googleapis.com/v1beta1/{op['name']}")
            if state.get("done"):
                if "error" in state:
                    sys.exit(f"addFirebase: {state['error']}")
                break
            time.sleep(4)
        print("Firebase added to", PROJECT)
    have = {s["name"].rsplit("/", 1)[-1] for s in call("GET", f"{API}/projects/{PROJECT}/sites").get("sites", [])}
    for site in FIREBASE_SITES:
        if site in have:
            print("site exists:", site)
            continue
        call("POST", f"{API}/projects/{PROJECT}/sites?siteId={site}", {})
        print("site created:", site)
    listed = subprocess.run(wrangler("pages", "project", "list"), cwd=ROOT, capture_output=True, text=True).stdout
    if f" {PAGES_PROJECT} " in listed:
        print("Pages project exists:", PAGES_PROJECT)
    else:
        # --force: since the evening of 1 Dec 2026 Wrangler (4.164 and 4.170 alike) hands `pages project create` to
        # Cloudflare's new Workers-based Pages, which failed with nothing made ("Missing entry-point"); --force makes a
        # regular Pages project, the kind that gives a <name>.pages.dev address.
        subprocess.run(wrangler("pages", "project", "create", PAGES_PROJECT, "--production-branch", "main", "--force"), cwd=ROOT, check=True)
        print("Pages project created:", PAGES_PROJECT)


def files() -> dict[str, bytes]:
    return {
        "/" + path.relative_to(WORK).as_posix(): gzip.compress(path.read_bytes(), compresslevel=9, mtime=0)
        for path in sorted(WORK.rglob("*"))
        if path.is_file()
    }


def firebase(site: str, blobs: dict[str, bytes], commit: str) -> None:
    version = call("POST", f"{API}/sites/{site}/versions", {"config": CONFIG, "labels": {"commit": commit}})["name"]
    listing = {rel: hashlib.sha256(blob).hexdigest() for rel, blob in blobs.items()}
    by_hash = {listing[rel]: blob for rel, blob in blobs.items()}
    res = call("POST", f"{API}/{version}:populateFiles", {"files": listing})
    needed = res.get("uploadRequiredHashes") or []
    print(f"{site}: uploading {len(needed)} of {len(by_hash)} files", flush=True)
    # One at a time took over 15 minutes for the first 769 files; 8 at once.
    with ThreadPoolExecutor(max_workers=8) as pool:
        for done in pool.map(lambda h: call("POST", f"{res['uploadUrl']}/{h}", raw=by_hash[h]), needed):
            pass
    call("PATCH", f"{API}/{version}?update_mask=status", {"status": "FINALIZED"})
    call("POST", f"{API}/sites/{site}/releases?versionName={version}", {})
    print(f"released https://{site}.web.app ({len(needed)} of {len(by_hash)} files uploaded)", flush=True)


def wrangler(*args: str) -> list[str]:
    return ["npx", "--yes", "wrangler@4", *args]


def pages(commit: str) -> None:
    subprocess.run(wrangler("pages", "deploy", str(WORK), "--project-name", PAGES_PROJECT, "--branch", "main",
                            "--commit-hash", commit, "--commit-message", f"ECE course from main {commit}", "--commit-dirty=true"),
                   cwd=ROOT, check=True)
    print(f"released https://{PAGES_PROJECT}.pages.dev")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--setup", action="store_true", help="add Firebase, the sites and the Pages project, then stop")
    ap.add_argument("--only", choices=["firebase", "pages"], help="publish to one host only")
    args = ap.parse_args()
    if args.setup:
        setup()
        return
    commit = build()
    print(f"built {sum(1 for p in WORK.rglob('*') if p.is_file())} files from origin/main {commit}", flush=True)
    if args.only in (None, "firebase"):
        blobs = files()
        for site in FIREBASE_SITES:
            firebase(site, blobs, commit)
    if args.only in (None, "pages"):
        pages(commit)


if __name__ == "__main__":
    main()
