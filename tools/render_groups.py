"""Renders the Facebook group posts in groups/*.yaml: carousels (4 slides) and reels.
  python tools/render_groups.py groups/2026-12-25_29.yaml
Facebook closed its groups API, so these are uploaded in the browser, not by the bot."""
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from bot.cards import FINE, reel, save, slide  # noqa: E402
from bot.common import ROOT  # noqa: E402

DECOS = {"longbeach": "glow", "homebuyer": "frame", "southbay": "arcs"}
for p in yaml.safe_load(open(sys.argv[1], encoding="utf-8")):
    base = ROOT / "groups" / "media" / f"{p['day']}-{p['group']}-{p['slot']}"
    edu = p["group"] == "homebuyer"
    if p["kind"] == "carousel":
        for n, s in enumerate(p["slides"], 1):
            save(slide(s, p["theme"], n, 4, DECOS[p["group"]], FINE if n == 4 and edu else None),
                 base.with_name(base.name + f"-{n}.jpg"))
    else:
        reel(p["beats"], base.with_suffix(".mp4"), p["theme"], p.get("art", "waves"), p.get("photo"),
             fine=FINE if edu else None)
