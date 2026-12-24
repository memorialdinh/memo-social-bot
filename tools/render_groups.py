"""Renders the Facebook group posts in groups/*.yaml: carousels (4 slides) and reels.
  python tools/render_groups.py groups/2026-12-25_29.yaml
Facebook closed its groups API, so these are uploaded in the browser, not by the bot."""
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from bot.cards import FINE, photo_info, reel, save, slide  # noqa: E402
from bot.common import ROOT  # noqa: E402

DECOS = {"longbeach": "glow", "homebuyer": "frame", "southbay": "arcs"}
new_only = "--new-photos" in sys.argv   # the Prepare run: only posts whose photo just arrived
done_f = ROOT / "groups" / "media" / "with-photos.txt"
done = set(done_f.read_text().split()) if done_f.exists() else set()
caps = []
for p in yaml.safe_load(open(sys.argv[1], encoding="utf-8")):
    name = f"{p['day']}-{p['group']}-{p['slot']}"
    keys = [k for k in [p.get("photo")] + [s.get("photo") for s in p.get("slides", [])] if k and photo_info(k)[0]]
    credit = "".join(f"\n\n{'Stock photo' if photo_info(k)[1].get('stock') else 'Photo'}: {photo_info(k)[1]['by']} / Unsplash" for k in dict.fromkeys(keys))
    caps.append(f"## {name}\n{p['caption']}{credit}\n")
    if new_only and (not keys or name in done):
        continue
    if keys:
        done.add(name)
    base = ROOT / "groups" / "media" / f"{p['day']}-{p['group']}-{p['slot']}"
    edu = p["group"] == "homebuyer"
    if p["kind"] == "carousel":
        for n, s in enumerate(p["slides"], 1):
            save(slide(s, p["theme"], n, 4, DECOS[p["group"]], FINE if n == 4 and edu else None),
                 base.with_name(base.name + f"-{n}.jpg"))
    else:
        reel(p["beats"], base.with_suffix(".mp4"), p["theme"], p.get("art", "waves"), p.get("photo"),
             fine=FINE if edu else None)
done_f.parent.mkdir(parents=True, exist_ok=True)
done_f.write_text("\n".join(sorted(done)) + "\n")
Path(sys.argv[1]).with_suffix(".captions.md").write_text("\n".join(caps), encoding="utf-8")
