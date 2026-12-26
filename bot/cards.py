"""Logo-first designs: no headshot (Memo, Dec 24 2026: "try not to use too much of a
headshot, just a logo" for the Facebook groups and both Prestige pages).

  slide()  one 1080x1350 card: headline, short text, source, logo, line-art or photo
  reel()   a short vertical video made of on-screen lines ("beats")
  meme()   original meme layouts: receipt, pie, bars, translator, thread, alerts

A slide with `photo: <key>` uses that Unsplash photo from assets/photos/ and prints
"Photo: <name> / Unsplash". If the photo isn't there yet, the line art is used instead.
"""
from __future__ import annotations

import math
import subprocess
import tempfile
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageOps

from .common import ASSETS, CFG, ROOT
from .render import (GOLD_FOIL, THEMES, WHITE, _rgb, background, caps, cta_button, fit_text, foil_fill, font,
                     hairline, logo_layer, rgba, shape, text_layer)

T = {t.name: t for t in THEMES}
B = CFG["brand"]
ID_LINE = f'{B["name"]} · {B["team"]} · {B["brokerage"]} · DRE #{B["dre"]}'
FINE = ("General info only, not legal, tax or lending advice. Info as of Dec 2026. "
        "Verify with the official source. Equal Housing Opportunity.")
M = 84


def mix(th, over, a: float) -> tuple:
    """A solid tint of `over` on the theme's ground (ImageDraw can't blend see-through fills)."""
    b, o = _rgb(th.bg2), _rgb(over)
    return tuple(int(b[i] + (o[i] - b[i]) * a) for i in range(3)) + (255,)


def photo_info(key):
    p = ASSETS / "photos.yaml"
    lib = yaml.safe_load(p.read_text(encoding="utf-8")) if p.exists() else {}
    f = ASSETS / "photos" / f"{key}.jpg"
    return (f, (lib or {}).get(key) or {}) if key and f.exists() else (None, {})


# ── line art ─────────────────────────────────────────────────
def motif(name: str, size: int, color, w: float = 5) -> Image.Image:
    """Simple original line drawings on a 100x100 grid."""
    def draw(d, k):
        u = size * k / 100
        lw = max(2, int(w * k))
        c = _rgb(color) + (255,) if isinstance(color, str) else color

        def P(*pts):
            d.line([(x * u, y * u) for x, y in pts], fill=c, width=lw, joint="curve")

        def E(cx, cy, r, a0=0, a1=360):
            d.arc(((cx - r) * u, (cy - r) * u, (cx + r) * u, (cy + r) * u), a0, a1, fill=c, width=lw)

        def wave(y, x0=6, x1=94, a=3.2, n=5):
            P(*[(x0 + (x1 - x0) * i / 120, y + a * math.sin(i / 120 * n * 2 * math.pi)) for i in range(121)])
        if name == "house":
            P((10, 50), (50, 16), (90, 50)); P((20, 43), (20, 86), (80, 86), (80, 43))
            P((42, 86), (42, 62), (58, 62), (58, 86)); P((66, 30), (66, 18), (75, 18), (75, 37))
        elif name == "key":
            E(28, 50, 18); E(28, 50, 6); P((46, 50), (92, 50)); P((80, 50), (80, 64)); P((90, 50), (90, 62))
        elif name == "waves":
            for y in (36, 52, 68):
                wave(y)
        elif name == "sunset":
            E(50, 56, 24, 180, 360); P((8, 56), (92, 56))
            for a in range(200, 341, 28):
                r = math.radians(a)
                P((50 + 31 * math.cos(r), 56 + 31 * math.sin(r)), (50 + 41 * math.cos(r), 56 + 41 * math.sin(r)))
            wave(68, 18, 82, 2, 4); wave(79, 30, 70, 2, 3)
        elif name == "pier":
            P((6, 44), (94, 44)); P((6, 50), (94, 50))
            for x in (16, 34, 52, 70, 88):
                P((x, 50), (x, 76))
            P((60, 44), (60, 26), (86, 26), (86, 44)); P((56, 26), (73, 14), (90, 26)); wave(80)
        elif name == "ship":
            P((6, 60), (94, 56), (84, 78), (16, 78), (6, 60)); P((20, 59), (20, 48), (80, 46), (80, 56))
            for x in (30, 46, 62):
                P((x, 47), (x + 2, 28), (x + 11, 28), (x + 10, 47))
            wave(88)
        elif name == "cup":
            P((20, 42), (26, 82), (66, 82), (72, 42), (20, 42)); E(73, 58, 11, 270, 100)
            for x in (34, 46, 58):
                P(*[(x + 3 * math.sin(i / 4), 34 - i) for i in range(20)])
        elif name == "taco":
            E(50, 74, 40, 180, 360); P((10, 74), (90, 74))
            P(*[(12 + i * 0.76, 74 - 40 * math.sin(math.acos(max(-1, min(1, (12 + i * 0.76 - 50) / 40)))) - 5
                 - 4 * abs(math.sin(i / 5))) for i in range(101)])
        elif name == "bowl":
            E(50, 48, 38, 0, 180); P((8, 48), (92, 48)); P((62, 44), (90, 12)); P((54, 44), (80, 10))
            wave(40, 18, 52, 3, 3)
        elif name == "pan":
            for y in (74, 63, 52):
                d.rounded_rectangle((18 * u, y * u, 82 * u, (y + 9) * u), radius=4.5 * u, outline=c, width=lw)
            P((8, 88), (92, 88)); P((43, 52), (43, 44), (57, 44), (57, 52))
        elif name == "bike":
            E(24, 66, 17); E(76, 66, 17); P((24, 66), (40, 40), (66, 40), (76, 66)); P((24, 66), (48, 66), (66, 40))
            P((48, 66), (37, 34)); P((31, 34), (43, 34)); P((66, 40), (62, 28), (72, 28))
        elif name == "fireworks":
            for cx, cy, r, n in ((36, 40, 26, 12), (72, 30, 16, 10), (70, 70, 12, 8)):
                for i in range(n):
                    a = 2 * math.pi * i / n
                    P((cx + r * 0.38 * math.cos(a), cy + r * 0.38 * math.sin(a)),
                      (cx + r * math.cos(a), cy + r * math.sin(a)))
        elif name == "palm":
            P(*[(50 + 7 * math.sin(i / 26), 40 + i) for i in range(50)])
            for dx, dy in ((-34, 6), (-26, -16), (0, -26), (26, -16), (34, 6)):
                P(*[(50 + dx * t / 12, 40 + dy * t / 12 - 11 * math.sin(math.pi * t / 12)) for t in range(13)])
        elif name == "bird":
            P((14, 60), (30, 48), (52, 46), (70, 34), (78, 26), (88, 30), (80, 36), (74, 52), (56, 66), (32, 66), (14, 60))
            P((46, 66), (44, 84)); P((56, 66), (58, 84)); wave(88, 24, 80, 1.6, 4)
        elif name == "paper":
            P((24, 12), (64, 12), (78, 26), (78, 88), (24, 88), (24, 12)); P((64, 12), (64, 26), (78, 26))
            for y in (40, 52, 64):
                P((34, y), (68, y))
            P(*[(36 + i, 77 + 3 * math.sin(i / 2)) for i in range(26)])
        elif name == "money":
            d.rounded_rectangle((10 * u, 30 * u, 90 * u, 72 * u), radius=4 * u, outline=c, width=lw)
            E(50, 51, 12); P((18, 38), (24, 38)); P((76, 64), (82, 64)); P((16, 80), (84, 80))
        elif name == "shop":
            P((16, 40), (16, 86), (84, 86), (84, 40)); P((10, 40), (18, 18), (82, 18), (90, 40), (10, 40))
            for x in (18, 34, 50, 66, 82):
                E(x, 40, 8, 0, 180)
            P((56, 86), (56, 60), (72, 60), (72, 86)); d.rectangle((26 * u, 60 * u, 46 * u, 74 * u), outline=c, width=lw)
        elif name == "building":
            P((22, 88), (22, 22), (58, 22), (58, 88)); P((58, 44), (82, 44), (82, 88)); P((8, 88), (92, 88))
            for x in (32, 46):
                for y in (34, 48, 62, 76):
                    P((x - 3, y), (x + 3, y))
            for y in (56, 70):
                P((67, y), (74, y))
        else:   # chat
            d.rounded_rectangle((10 * u, 16 * u, 74 * u, 54 * u), radius=9 * u, outline=c, width=lw)
            P((24, 54), (20, 66), (36, 54))
            d.rounded_rectangle((36 * u, 62 * u, 90 * u, 88 * u), radius=8 * u, outline=c, width=lw)
            for x in (30, 42, 54):
                E(x, 35, 1.6)
    return shape(size, size, draw)


# ── ground, header, footer ───────────────────────────────────
def ground(w, h, th, deco, variant, photo=None):
    f, info = photo_info(photo)
    if not f:
        return background(w, h, th, deco, variant), None
    im = ImageOps.fit(Image.open(f).convert("RGB"), (w, h), Image.LANCZOS).convert("RGBA")
    ramp = Image.new("L", (1, h))
    tall = h > w * 1.4
    t1, t2 = (0.15, 0.225) if tall else (0.13, 0.235)     # solid behind the logo, then fades into the photo
    b1, b2, top_a = (0.29, 0.56, 0.12) if tall else (0.36, 0.62, 0.0)
    clamp = lambda v: min(1.0, max(0.0, v))
    ramp.putdata([int(255 * max(0.9 * clamp((t2 - y / h) / (t2 - t1)),
                                top_a + (0.94 - top_a) * clamp((y / h - b1) / (b2 - b1)) if y / h > b1 else top_a * clamp((y / h - t1) / 0.1)))
                  for y in range(h)])
    im.paste(Image.new("RGBA", (w, h), (10, 10, 10, 255)), (0, 0), ramp.resize((w, h)))
    return im, f'{"Stock photo" if info.get("stock") else "Photo"}: {info.get("by", "")} / Unsplash'


def frame(im, th, n=None, total=None, credit=None, fine=None, top=64, bottom=56):
    """Logo, page count, identity line. Returns the usable (top, bottom)."""
    w, h = im.size
    lg = logo_layer(58, th)
    im.alpha_composite(lg, (M, top))
    if n:
        c = caps(f"{n} / {total}", font("head", "Medium", 24), th.accent, 3)
        im.alpha_composite(c, (w - M - c.width, top + (lg.height - c.height) // 2))
    y1 = top + lg.height + 26
    im.alpha_composite(hairline(w - 2 * M, th.line, 2), (M, y1))
    y = h - bottom
    lines = [(ID_LINE, th.body)]
    if credit:
        lines.append((credit, th.muted))
    for t, col in reversed(lines):
        ti, _ = text_layer(t, font("body", "Regular", 21), w - 2 * M, color=col, line_gap=1.2)
        y -= ti.height
        im.alpha_composite(ti, (M, y))
    if fine:
        ti, _ = text_layer(fine, font("body", "Regular", 21), w - 2 * M, color=th.muted, line_gap=1.25)
        y -= ti.height + 8
        im.alpha_composite(ti, (M, y))
    y -= 18
    im.alpha_composite(hairline(w - 2 * M, th.line_soft, 2), (M, y))
    return y1 + 2, y - 26


def slide(s: dict, theme: str, n: int, total: int, deco="glow", fine=None, size=(1080, 1350)) -> Image.Image:
    f, _ = photo_info(s.get("photo"))
    th = T["noir"] if f else T[theme]
    w, h = size
    im, credit = ground(w, h, th, deco, n, s.get("photo"))
    y0, y1 = frame(im, th, n, total, credit, fine)
    tl = dict(color=th.fg, gold=th.accent, foil=th.foil, hl=th.hl, hl_fg=th.hl_fg)
    parts = []
    if s.get("kicker"):
        parts.append((caps(s["kicker"], font("body", "SemiBold", 23), th.accent, 6), 24))
    parts.append((fit_text(s["headline"], "head", "Bold", w - 2 * M, 4, 104 if n == 1 else 84, 52, line_gap=1.03, **tl), 14))
    if s.get("body"):
        parts.append((text_layer(s["body"], font("body", "Regular", 40), w - 2 * M, color=th.body, gold=th.accent,
                                 line_gap=1.32)[0], 14))
    if s.get("button"):   # the free offer and where to get it
        parts.append((cta_button(s["button"], w - 2 * M, th, True), 20))
    if s.get("source"):
        parts.append((text_layer("Source: " + s["source"], font("body", "Medium", 25), w - 2 * M, color=th.accent)[0], 0))
    th_ = sum(p.height + g for p, g in parts)
    y = y1 - th_
    free = y - y0
    if not f and free > 170:
        ms = min(int(free - 60), 480)
        mo = motif(s.get("motif", "house"), ms, th.accent, 5)
        if th.foil:
            mo = foil_fill(mo.getchannel("A"), th.foil)
        im.alpha_composite(mo, (M - int(ms * 0.05), y0 + (free - ms) // 2))
    for p, g in parts:
        im.alpha_composite(p, (M, y))
        y += p.height + g
    return im


# ── reels ────────────────────────────────────────────────────
def reel(beats, out: Path, theme="noir", art="waves", photo=None, sec=2.2, fine=None):
    """On-screen lines that change every ~2 seconds. The first one is the hook."""
    w, h, fps, fade = 1080, 1920, 30, 0.3
    f, _ = photo_info(photo)
    th = T["noir"] if f else T[theme]
    base, credit = ground(w, h, th, "glow", 0, photo)
    y0, y1 = frame(base, th, None, None, credit, fine, top=200, bottom=330)
    with tempfile.TemporaryDirectory() as td:
        cmd = ["ffmpeg", "-y", "-loglevel", "error"]
        for i, b in enumerate(beats):
            im = base.copy()
            t = fit_text(b, "head", "Bold", w - M - 150, 5, 138, 70, line_gap=1.04, color=th.fg, gold=th.accent,
                         foil=th.foil, hl=th.hl, hl_fg=th.hl_fg)
            ty = y0 + int((y1 - y0 - t.height) * 0.66)
            if not f:
                ms = min(400, ty - y0 - 70)
                if ms > 140:
                    mo = motif(art, ms, th.accent, 5)
                    im.alpha_composite(foil_fill(mo.getchannel("A"), th.foil) if th.foil else mo, (M - 16, ty - ms - 40))
            im.alpha_composite(t, (M, ty))
            bw = (w - M - 150 - 12 * (len(beats) - 1)) // len(beats)
            for j in range(len(beats)):
                im.alpha_composite(Image.new("RGBA", (bw, 5), rgba(th.accent, 255 if j <= i else 70)),
                                   (M + j * (bw + 12), y1 - 6))
            im.convert("RGB").save(f"{td}/{i}.jpg", quality=95)
            cmd += ["-loop", "1", "-framerate", str(fps), "-t", str(sec + fade), "-i", f"{td}/{i}.jpg"]
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
        fc, last = [], "0:v"
        for i in range(1, len(beats)):
            fc.append(f"[{last}][{i}:v]xfade=transition=slideup:duration={fade}:offset={sec * i:.2f}[v{i}]")
            last = f"v{i}"
        out.parent.mkdir(parents=True, exist_ok=True)
        cmd += ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", f"{len(beats)}:a", "-t",
                f"{sec * len(beats):.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(out)]
        subprocess.run(cmd, check=True)


# ── memes ────────────────────────────────────────────────────
def meme(m: dict, size=(1080, 1350)) -> Image.Image:
    w, h = size
    th = T[m.get("theme", "noir")]
    im = background(w, h, th, "glow", 0)
    y0, y1 = frame(im, th)
    iw = w - 2 * M
    head = fit_text(m["title"], "head", "Bold", iw, 3, 82, 50, line_gap=1.04, color=th.fg, gold=th.accent,
                    foil=th.foil, hl=th.hl, hl_fg=th.hl_fg)
    im.alpha_composite(head, (M, y0 + 34))
    y = y0 + 34 + head.height + 26
    room = y1 - y
    d = ImageDraw.Draw(im)
    F, kind = font, m["layout"]
    ink, acc, body = _rgb(th.fg) + (255,), _rgb(th.accent) + (255,), _rgb(th.body) + (255,)
    if kind == "bars":
        rows = m["rows"]
        rh = room // len(rows)
        for i, (lab, v) in enumerate(rows):
            yy = y + i * rh
            d.text((M, yy), lab, font=F("body", "Medium", 36), fill=ink)
            d.rounded_rectangle((M, yy + 52, w - M, yy + 52 + 40), radius=6, fill=mix(th, th.accent, 0.2))
            d.rounded_rectangle((M, yy + 52, M + max(12, int(iw * v / 100)), yy + 52 + 40), radius=6, fill=acc)
    elif kind == "pie":
        r = min(room - 210, iw) // 2
        cx, cy = w // 2, y + r

        def pie(dr, k):
            a, cols = -90, [acc, rgba(th.fg, 255), rgba(th.muted, 255)]
            for (lab, v), c in zip(m["rows"], cols):
                dr.pieslice((0, 0, 2 * r * k - 1, 2 * r * k - 1), a, a + 3.6 * v, fill=c, outline=_rgb(th.bg) + (255,), width=5 * k)
                a += 3.6 * v
        im.alpha_composite(shape(2 * r, 2 * r, pie), (cx - r, cy - r))
        yy = y + 2 * r + 34
        for (lab, v), c in zip(m["rows"], [acc, rgba(th.fg, 255), rgba(th.muted, 255)]):
            d.rectangle((M, yy + 10, M + 28, yy + 38), fill=c)
            d.text((M + 48, yy), lab, font=F("body", "Medium", 35), fill=ink)
            yy += 58
    elif kind == "translator":
        rh = room // len(m["rows"])
        for i, (a, b) in enumerate(m["rows"]):
            yy = y + i * rh
            d.line((M, yy, w - M, yy), fill=th.line, width=2)
            im.alpha_composite(caps(a, F("body", "SemiBold", 25), th.accent, 4), (M, yy + 20))
            t, _ = text_layer(b, F("head", "Medium", 44), iw, color=th.fg, gold=th.accent, foil=th.foil, line_gap=1.05)
            im.alpha_composite(t, (M, yy + 58))
    elif kind == "receipt":
        pw, px = 780, (w - 780) // 2
        d.rectangle((px, y, px + pw, y1), fill=(250, 248, 243, 255))
        for x in range(px, px + pw, 26):
            d.polygon([(x, y1), (x + 13, y1 - 16), (x + 26, y1)], fill=_rgb(th.bg2) + (255,))
        dk, yy = (28, 26, 23, 255), y + 34
        rh = (y1 - y - 190) // len(m["rows"])
        for a, b in m["rows"]:
            d.text((px + 44, yy), a, font=F("body", "Regular", 33), fill=dk)
            d.text((px + pw - 44, yy), b, font=F("body", "SemiBold", 33), fill=dk, anchor="ra")
            yy += rh
        d.line((px + 44, yy, px + pw - 44, yy), fill=dk, width=3)
        d.text((px + 44, yy + 24), m["total"][0], font=F("head", "Bold", 40), fill=dk)
        d.text((px + pw - 44, yy + 24), m["total"][1], font=F("head", "Bold", 40), fill=dk, anchor="ra")
    elif kind == "thread":
        bub = []
        for who, t in m["rows"]:
            tx, n = text_layer(t, F("body", "Medium", 40), 620, color=OB if who == "me" else th.fg, line_gap=1.22)
            tw = max(1, tx.getbbox()[2])
            bub.append((who, tx.crop((0, 0, tw, tx.height)), tw))
        gap = max(14, min(34, (room - sum(b[1].height + 40 for b in bub)) // max(1, len(bub) - 1)))
        yy = y
        for who, tx, tw in bub:
            bw, bh = tw + 60, tx.height + 40
            x = w - M - bw if who == "me" else M
            d.rounded_rectangle((x, yy, x + bw, yy + bh), radius=30, fill=acc if who == "me" else mix(th, th.fg, 0.15))
            im.alpha_composite(tx, (x + 30, yy + 20))
            yy += bh + gap
    elif kind == "alerts":
        rh = room // len(m["rows"])
        for i, (tm, t) in enumerate(m["rows"]):
            yy = y + i * rh
            d.rounded_rectangle((M, yy, w - M, yy + rh - 20), radius=24, fill=mix(th, th.fg, 0.09), outline=mix(th, th.accent, 0.3), width=2)
            im.alpha_composite(caps(tm, F("body", "SemiBold", 22), th.accent, 3), (M + 34, yy + 22))
            tx, _ = text_layer(t, F("body", "Medium", 38), iw - 68, color=th.fg, gold=th.accent, foil=th.foil, line_gap=1.2)
            im.alpha_composite(tx, (M + 34, yy + 54))
    return im


OB = B["colors"]["obsidian"]


def save(im: Image.Image, out: Path) -> str:
    out.parent.mkdir(parents=True, exist_ok=True)
    im.convert("RGB").save(out, "JPEG", quality=92)
    return str(out.relative_to(ROOT))


# ── Prestige pages: their own logo-first version of each queued item ─────────
def prestige_media(item, force=False) -> list[str]:
    """Slides for the two Prestige pages, from the item's `prestige_slides`."""
    slides = item.d.get("prestige_slides")
    if not slides:
        return []
    have = item.media_paths("prestige")
    if have and all(p.exists() for p in have) and not force:
        return []
    # Memo, Dec 26 2026 (12:23 PM): "Going forward I want this design" on the Prestige pages: the bold look, every time.
    try:
        from . import bold
        item.d["media"]["prestige"] = bold.draw(item, "prestige", False)
        item.d["prestige_look"] = {"cover": "bold"}
        item.save()
        return item.d["media"]["prestige"]
    except Exception as e:                      # no Chrome here: use the older looks so the page still gets its own artwork
        print(f"bold look unavailable for {item.day}/{item.id}: {e}")
    # Memo, Dec 26 2026: "Design different variation of post all the time". A different cover
    # and inside layout per post, never repeating the last few (bot/prestige_looks.py).
    from . import prestige_looks as looks
    seed = item.day.toordinal() * 7 + len(item.id) + ord(item.id[-1])
    look = item.d.get("prestige_look") or looks.choose(f"{item.day}/{item.id}", slides,
                                                       any(photo_info(s.get("photo"))[0] for s in slides), seed)
    item.d["prestige_look"] = {k: look[k] for k in ("cover", "inside", "theme")}
    rels = []
    for n, im in enumerate(looks.render(slides, look, T, ID_LINE, FINE, slide), 1):
        rels.append(save(im, item.path.parent / "media" / f"{item.id}-prestige-{n}.jpg"))
    item.d["media"]["prestige"] = rels
    item.save()
    return rels
