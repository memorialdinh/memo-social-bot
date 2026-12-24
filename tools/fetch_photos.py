"""Downloads the Unsplash photos listed in assets/photos.yaml (once each).

Runs in the Prepare workflow before render. A photo that can't be downloaded is
reported and skipped; anything that needs it falls back to a plain dark ground.
"""
from __future__ import annotations

import io
import sys
from pathlib import Path

import requests
import yaml
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "photos"


def main() -> int:
    lib = yaml.safe_load((ROOT / "assets" / "photos.yaml").read_text(encoding="utf-8")) or {}
    OUT.mkdir(parents=True, exist_ok=True)
    bad = 0
    for key, p in lib.items():
        out = OUT / f"{key}.jpg"
        if out.exists():
            continue
        try:
            r = requests.get(f"https://unsplash.com/photos/{p['id']}/download?force=true&w=1920", timeout=60)
            r.raise_for_status()
            im = ImageOps.exif_transpose(Image.open(io.BytesIO(r.content))).convert("RGB")
            im.thumbnail((1920, 1920))
            im.save(out, "JPEG", quality=86)
            print(f"saved {key} {im.size}")
        except Exception as e:
            bad += 1
            print(f"✗ {key} ({p['id']}): {type(e).__name__}: {str(e)[:160]}")
    print(f"fetch_photos: {bad} missing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
