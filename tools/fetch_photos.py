"""Downloads the Unsplash photos listed in assets/photos.yaml (once each), through
Unsplash's official free API. Needs the UNSPLASH_ACCESS_KEY secret (unsplash.com/developers).
Without it nothing is downloaded and the graphics use line art instead.

Follows the API rules: reports each download to Unsplash, and takes the photographer's
name from Unsplash itself so the credit is right. Runs in the Prepare workflow.
"""
from __future__ import annotations

import io
import os
import sys
from pathlib import Path

import requests
import yaml
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "photos"
MAX_PER_RUN = 20   # two calls each; the free key allows 50 an hour


def main() -> int:
    key = os.environ.get("UNSPLASH_ACCESS_KEY", "").strip()
    if not key:
        print("fetch_photos: UNSPLASH_ACCESS_KEY not set, skipping (line art is used)")
        return 0
    H = {"Authorization": f"Client-ID {key}", "Accept-Version": "v1"}
    lib = yaml.safe_load((ROOT / "assets" / "photos.yaml").read_text(encoding="utf-8")) or {}
    OUT.mkdir(parents=True, exist_ok=True)
    got = bad = 0
    # photos the group posts are waiting for come first
    waiting = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "groups").glob("*.yaml"))
    for name, p in sorted(lib.items(), key=lambda kv: f"photo: {kv[0]}\n" not in waiting):
        out = OUT / f"{name}.jpg"
        if out.exists() or got >= MAX_PER_RUN:
            continue
        try:
            r = requests.get(f"https://api.unsplash.com/photos/{p['id']}", headers=H, timeout=60)
            r.raise_for_status()
            j = r.json()
            if j["user"]["name"].strip() != str(p["by"]).strip():
                raise ValueError(f"credit says {p['by']!r} but Unsplash says {j['user']['name']!r}; fix photos.yaml")
            requests.get(j["links"]["download_location"], headers=H, timeout=60).raise_for_status()
            img = requests.get(j["urls"]["raw"] + "&w=1920&fm=jpg&q=85", timeout=60)
            img.raise_for_status()
            im = ImageOps.exif_transpose(Image.open(io.BytesIO(img.content))).convert("RGB")
            im.save(out, "JPEG", quality=86)
            got += 1
            print(f"saved {name} {im.size} by {p['by']}")
        except Exception as e:
            bad += 1
            print(f"✗ {name} ({p['id']}): {type(e).__name__}: {str(e)[:160]}")
            if getattr(getattr(e, "response", None), "status_code", 0) in (401, 403, 429):
                break
    print(f"fetch_photos: {got} saved, {bad} failed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
