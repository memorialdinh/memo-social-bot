"""Different looks for the Prestige pages (Memo, Dec 26 2026: "Design different variation of
post all the time to make it engaging").

Before this, every Prestige slide used one layout (logo, line icon, headline at the bottom)
and only the colors changed, so the feed read as one repeated template. Now each carousel
gets a COVER layout and an INSIDE layout, picked so the last few posts never repeat, and
fitted to the content (a big-number cover only when the headline has a number, a question
cover only when it asks a question, a photo cover only when there's a photo).

Rules kept from cards.py: logo-first, no headshot; the real co-branded logo file, only
scaled evenly; identity line + fine print on every slide; Unsplash credit on photo slides.
"""
from __future__ import annotations

import json
import re
from datetime import date

from PIL import Image, ImageDraw

from .common import ASSETS, DATA
from .render import (_rgb, background, caps, cta_button, fit_text, foil_fill, font, hairline, rgba, shape,
                     text_layer)

W, H = 1080, 1350
M = 84
HISTORY = DATA / "prestige_looks.json"

COVERS = ["classic", "bignum", "editorial", "goldblock", "banner", "split", "question", "contents", "outline"]
INSIDES = ["classic", "step", "card", "centered"]
# light grounds use the black logo, dark ones the gold logo (render.logo_layer)
THEME_FOR = {
    "editorial": ("ivory", "porcelain", "noir", "carbon"),
    "goldblock": ("goldrush",),
    "banner": ("noir", "graphite", "aurum"),
    "outline": ("noir", "aurum", "silver"),
    "bignum": ("noir", "ivory", "silver", "graphite", "porcelain"),
    "question": ("noir", "slate", "ivory", "graphite"),
    "contents": ("ivory", "noir", "carbon", "graphite"),
    "split": ("noir", "ivory", "graphite", "porcelain"),
    "classic": ("noir", "ivory", "graphite", "porcelain", "silver"),
}


# ── choosing ─────────────────────────────────────────────────
def _plain(s: str) -> str:
    return re.sub(r"\*", "", s or "")


def big_number(headline: str) -> tuple[str, str] | None:
    """('$1,283,100', rest of the headline) when the headline carries a stat worth blowing up."""
    m = re.search(r"\$?\d[\d,.]*\s?(%|K|M|B|years?|days?|months?|homes?)?", _plain(headline), re.I)
    if not m or len(m.group(0).strip()) < 2:
        return None
    num = m.group(0).strip()
    rest = (_plain(headline)[:m.start()] + _plain(headline)[m.end():]).strip(" :,-–—")
    return num, rest


def fits(cover: str, slides: list[dict], has_photo: bool) -> bool:
    h = _plain(slides[0].get("headline", ""))
    if cover == "bignum":
        return big_number(h) is not None
    if cover == "question":
        return "?" in h
    if cover == "contents":
        return len(slides) >= 3
    if cover == "split":
        return True
    if cover == "outline":
        return len(h) <= 42
    return True


def _load() -> list[dict]:
    try:
        return json.loads(HISTORY.read_text())
    except Exception:  # noqa: BLE001
        return []


def choose(item_key: str, slides: list[dict], has_photo: bool, seed: int) -> dict:
    """Pick cover + inside + theme. Same item always gets the same look (re-renders are stable);
    a new item avoids the covers of the last 5 looks and the insides/themes of the last 2."""
    hist = _load()
    for h in hist:
        if h.get("key") == item_key:
            return h
    rich = any(k in sl for sl in slides for k in ("compare", "rows", "steps", "checks", "bubble"))
    story_recent = sum(1 for h in hist[-2:] if h.get("cover") == "story")
    if rich or story_recent < 2:
        look = {"key": item_key, "cover": "story", "inside": "story", "theme": "story", "day": date.today().isoformat()}
        hist.append(look)
        HISTORY.write_text(json.dumps(hist[-60:], indent=1))
        return look
    recent = [h for h in hist if h.get("cover") != "story"][-5:]
    used_c = [h["cover"] for h in recent]
    used_i = [h["inside"] for h in hist[-2:]]
    used_t = [h["theme"] for h in hist[-2:]]
    order = COVERS[seed % len(COVERS):] + COVERS[:seed % len(COVERS)]
    cover = next((c for c in order if c not in used_c and fits(c, slides, has_photo)),
                 next(c for c in order if fits(c, slides, has_photo)))
    inside = next((i for i in INSIDES[seed % 4:] + INSIDES[:seed % 4] if i not in used_i), "classic")
    themes = THEME_FOR[cover]
    theme = next((t for t in themes[seed % len(themes):] + themes[:seed % len(themes)] if t not in used_t), themes[0])
    look = {"key": item_key, "cover": cover, "inside": inside, "theme": theme, "day": date.today().isoformat()}
    hist.append(look)
    HISTORY.write_text(json.dumps(hist[-60:], indent=1))
    return look


# ── shared pieces ────────────────────────────────────────────
def logo(height: int, light: bool) -> Image.Image:
    im = Image.open(ASSETS / "logos" / f"cobrand-{'black' if light else 'gold'}.png").convert("RGBA")
    h = int(height * 1.45)
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


def footer(im, th, id_line, credit=None, fine=None, center=False, light=None) -> int:
    """Identity line (+ photo credit, + fine print) at the bottom. Returns the y above it."""
    light = th.light if light is None else light
    body = "#2a2824" if light else th.body
    muted = "#5d5a53" if light else th.muted
    y = H - 56
    lines = [(id_line, body)] + ([(credit, muted)] if credit else [])
    if fine:
        lines = [(fine, muted)] + lines
    for t, col in reversed(lines):
        ti, _ = text_layer(t, font("body", "Regular", 21), W - 2 * M, color=col, line_gap=1.22,
                           align="center" if center else "left")
        y -= ti.height + 4
        im.alpha_composite(ti, (M, y))
    y -= 16
    im.alpha_composite(hairline(W - 2 * M, rgba(th.accent, 90), 2), (M, y))
    return y - 24


def header(im, th, n, total, center=False, light=None):
    light = th.light if light is None else light
    lg = logo(54, light)
    x = (W - lg.width) // 2 if center else M
    im.alpha_composite(lg, (x, 62))
    if n and not center:
        c = caps(f"{n} / {total}", font("head", "Medium", 24), th.accent if not light else "#3a3833", 3)
        im.alpha_composite(c, (W - M - c.width, 62 + (lg.height - c.height) // 2))
    return 62 + lg.height + 30


def tl(th):
    return dict(color=th.fg, gold=th.accent, foil=th.foil, hl=th.hl, hl_fg=th.hl_fg)


def swipe(th, text="SWIPE  →") -> Image.Image:
    return caps(text, font("head", "SemiBold", 24), th.accent, 6)


def stack(im, parts, x, y, center=False):
    for p, g in parts:
        im.alpha_composite(p, ((W - p.width) // 2 if center else x, y))
        y += p.height + g
    return y


def height(parts):
    return sum(p.height + g for p, g in parts)


def body_txt(s, th, size=40, center=False, width=None):
    return text_layer(s, font("body", "Regular", size), width or W - 2 * M, color=th.body, gold=th.accent,
                      line_gap=1.32, align="center" if center else "left")[0]


def source_txt(s, th, center=False):
    return text_layer("Source: " + s, font("body", "Medium", 25), W - 2 * M, color=th.accent,
                      align="center" if center else "left")[0]


# ── covers ───────────────────────────────────────────────────
def cover_bignum(im, s, th, ctx):
    num, rest = big_number(s["headline"])
    y0 = header(im, th, ctx["n"], ctx["total"])
    y1 = footer(im, th, ctx["id"], ctx["credit"], ctx["fine"])
    if s.get("kicker"):
        im.alpha_composite(caps(s["kicker"], font("body", "SemiBold", 24), th.accent, 6), (M, y0 + 40))
    # the number as large as fits the width
    size = 330
    while size > 120 and font("head", "Bold", size).getlength(num) > W - 2 * M:
        size -= 10
    f = font("head", "Bold", size)
    asc, desc = f.getmetrics()
    mask = Image.new("L", (W - 2 * M, asc + desc), 0)
    ImageDraw.Draw(mask).text((0, 0), num, font=f, fill=255)
    nimg = foil_fill(mask, th.foil) if th.foil else Image.new("RGBA", mask.size, _rgb(th.accent) + (255,))
    if not th.foil:
        nimg.putalpha(mask)
    parts = [(fit_text(rest or _plain(s["headline"]), "head", "Bold", W - 2 * M, 3, 76, 48, line_gap=1.05, **tl(th)), 22)]
    if s.get("body"):
        parts.append((body_txt(s["body"], th, 36), 14))
    if s.get("source"):
        parts.append((source_txt(s["source"], th), 0))
    y = y1 - height(parts)
    im.alpha_composite(nimg, (M - 6, y - nimg.height + 10))
    im.alpha_composite(hairline(220, th.accent, 4), (M, y - nimg.height - 24))
    stack(im, parts, M, y)


def cover_editorial(im, s, th, ctx):
    # thin inset frame, everything centered, logo top center: a magazine cover
    d = ImageDraw.Draw(im)
    d.rectangle((34, 34, W - 35, H - 35), outline=rgba(th.accent, 200), width=2)
    d.rectangle((44, 44, W - 45, H - 45), outline=rgba(th.accent, 90), width=1)
    y0 = header(im, th, 0, 0, center=True)
    y1 = footer(im, th, ctx["id"], ctx["credit"], ctx["fine"], center=True)
    parts = []
    if s.get("kicker"):
        parts.append((caps(s["kicker"], font("body", "SemiBold", 24), th.accent, 8), 34))
    parts.append((fit_text(s["headline"], "head", "Bold", W - 2 * M - 40, 4, 112, 60, line_gap=1.02, align="center", **tl(th)), 34))
    parts.append((hairline(120, th.accent, 3), 34))
    if s.get("body"):
        parts.append((body_txt(s["body"], th, 38, center=True), 20))
    parts.append((swipe(th, "SWIPE TO READ  →"), 0))
    y = y0 + (y1 - y0 - height(parts)) // 2
    stack(im, parts, M, y, center=True)


def cover_goldblock(im, s, th, ctx):
    # solid champagne ground, huge black type, black band at the bottom
    band_h = 300
    d = ImageDraw.Draw(im)
    d.rectangle((0, H - band_h, W, H), fill=_rgb("#0b0b0b") + (255,))
    y0 = header(im, th, ctx["n"], ctx["total"])
    if s.get("kicker"):
        im.alpha_composite(caps(s["kicker"], font("body", "Bold", 24), "#0b0b0b", 6), (M, y0 + 30))
    head = fit_text(s["headline"], "head", "Bold", W - 2 * M, 5, 132, 64, line_gap=0.98,
                    color="#0b0b0b", gold="#0b0b0b", hl="#0b0b0b", hl_fg="#e8d6b0")
    im.alpha_composite(head, (M, H - band_h - head.height - 50))
    # band: body + id line in light text
    class Dark:  # footer colors on the black band
        accent, body, muted, light = "#bca480", "#d2cdc4", "#8b887f", False
    y = H - band_h + 40
    if s.get("body"):
        b = text_layer(s["body"], font("body", "Regular", 36), W - 2 * M, color="#f6f4f0", gold="#e2c999", line_gap=1.3)[0]
        im.alpha_composite(b, (M, y))
    footer(im, Dark, ctx["id"], ctx["credit"], ctx["fine"], light=False)


def cover_banner(im, s, th, ctx):
    # a gold strip with the alert/kicker across the card, then the headline
    y0 = header(im, th, ctx["n"], ctx["total"])
    y1 = footer(im, th, ctx["id"], ctx["credit"], ctx["fine"])
    label = (s.get("kicker") or _banner_label(s)).upper()
    bh = 96
    by = y0 + 70
    strip = Image.new("RGBA", (W, bh))
    strip.alpha_composite(foil_fill(Image.new("L", (W, bh), 255), th.foil or ("#bca480",) * 5, horizontal=True))
    t = caps(label, font("head", "Bold", 34), "#0b0b0b", 6)
    strip.alpha_composite(t, (M, (bh - t.height) // 2 + 2))
    im.alpha_composite(strip, (0, by))
    parts = [(fit_text(s["headline"], "head", "Bold", W - 2 * M, 4, 120, 60, line_gap=1.0, **tl(th)), 26)]
    if s.get("body"):
        parts.append((body_txt(s["body"], th, 38), 16))
    if s.get("source"):
        parts.append((source_txt(s["source"], th), 0))
    stack(im, parts, M, y1 - height(parts))


def _banner_label(s):
    t = _plain(s.get("body", "") + " " + s.get("headline", "")).lower()
    if "law" in t or " sb " in t or " ab " in t:
        return "New law alert"
    if any(k in t for k in ("ordinance", "ban", "city says", "permit", "short-term")):
        return "Local rule update"
    if "?" in s.get("headline", ""):
        return "Quick question"
    return "Know this first"


def cover_split(im, s, th, ctx, photo=None):
    # top 48%: photo (credited) or a contrasting color block with big line art; bottom: text
    from .cards import motif
    top_h = int(H * 0.48)
    if photo is not None:
        from PIL import ImageOps
        im.paste(ImageOps.fit(photo, (W, top_h), Image.LANCZOS), (0, 0))
    else:
        block = "#bca480" if not th.light else "#101010"
        ImageDraw.Draw(im).rectangle((0, 0, W, top_h), fill=_rgb(block) + (255,))
        ms = 330
        mo = motif(s.get("motif", "house"), ms, "#101010" if not th.light else "#bca480", 6)
        im.alpha_composite(mo, (W - M - ms, (top_h - ms) // 2 + 30))
    # logo sits on a small plate so it reads on any photo
    lg = logo(50, False)
    plate = Image.new("RGBA", (lg.width + 56, lg.height + 40), (11, 11, 11, 235))
    plate.alpha_composite(lg, (28, 20))
    im.alpha_composite(plate, (0, 0))
    y1 = footer(im, th, ctx["id"], ctx["credit"], ctx["fine"])
    parts = []
    if s.get("kicker"):
        parts.append((caps(s["kicker"], font("body", "SemiBold", 24), th.accent, 6), 22))
    parts.append((fit_text(s["headline"], "head", "Bold", W - 2 * M, 3, 96, 54, line_gap=1.02, **tl(th)), 18))
    if s.get("body"):
        parts.append((body_txt(s["body"], th, 36), 0))
    y = top_h + 56
    if y + height(parts) > y1:
        y = y1 - height(parts)
    stack(im, parts, M, y)


def cover_question(im, s, th, ctx):
    # a giant faint "?" behind, the question big, "swipe for the answer"
    f = font("head", "Bold", 900)
    mask = Image.new("L", (700, 1000), 0)
    ImageDraw.Draw(mask).text((0, -120), "?", font=f, fill=46 if not th.light else 40)
    q = Image.new("RGBA", mask.size, _rgb(th.accent) + (255,))
    q.putalpha(mask)
    im.alpha_composite(q, (W - 470, 150))
    y0 = header(im, th, ctx["n"], ctx["total"])
    y1 = footer(im, th, ctx["id"], ctx["credit"], ctx["fine"])
    parts = []
    if s.get("kicker"):
        parts.append((caps(s["kicker"], font("body", "SemiBold", 24), th.accent, 6), 26))
    parts.append((fit_text(s["headline"], "head", "Bold", W - 2 * M - 260, 5, 112, 58, line_gap=1.02, **tl(th)), 30))
    if s.get("body"):
        parts.append((body_txt(s["body"], th, 38, width=W - 2 * M - 120), 34))
    pill_t = caps("Swipe for the answer  →", font("head", "SemiBold", 26), th.cta_fg, 4)
    pill = shape(pill_t.width + 72, pill_t.height + 40,
                 lambda d, k: d.rounded_rectangle((0, 0, (pill_t.width + 72) * k - 1, (pill_t.height + 40) * k - 1),
                                                  radius=(pill_t.height + 40) * k // 2, fill=_rgb(th.cta_bg) + (255,)))
    pill.alpha_composite(pill_t, (36, 22))
    parts.append((pill, 0))
    stack(im, parts, M, y0 + (y1 - y0 - height(parts)) // 2 + 40)


def cover_contents(im, s, th, ctx):
    # "inside this post": the next slides' headlines as a numbered list
    y0 = header(im, th, ctx["n"], ctx["total"])
    y1 = footer(im, th, ctx["id"], ctx["credit"], ctx["fine"])
    parts = []
    if s.get("kicker"):
        parts.append((caps(s["kicker"], font("body", "SemiBold", 24), th.accent, 6), 22))
    parts.append((fit_text(s["headline"], "head", "Bold", W - 2 * M, 3, 100, 56, line_gap=1.02, **tl(th)), 40))
    parts.append((caps("Inside", font("body", "SemiBold", 22), th.muted if not th.light else "#5d5a53", 8), 18))
    for i, nxt in enumerate(ctx["all"][1:5], 2):
        row = Image.new("RGBA", (W - 2 * M, 96), (0, 0, 0, 0))
        n = caps(f"{i:02d}", font("head", "Bold", 40), th.accent, 2)
        row.alpha_composite(n, (0, 22))
        t = fit_text(_plain(nxt.get("headline", "")), "head", "Medium", W - 2 * M - 120, 1, 40, 28,
                     color=th.fg, gold=th.fg)
        row.alpha_composite(t, (110, 26))
        row.alpha_composite(hairline(W - 2 * M, rgba(th.accent, 70), 1), (0, 94))
        parts.append((row, 4))
    stack(im, parts, M, max(y0 + 30, y1 - height(parts)))


def cover_outline(im, s, th, ctx):
    # huge outlined words, starred words solid gold
    y0 = header(im, th, ctx["n"], ctx["total"])
    y1 = footer(im, th, ctx["id"], ctx["credit"], ctx["fine"])
    words = []
    for wd in re.findall(r"\*[^*]+\*|\S+", s["headline"]):
        gold = wd.startswith("*")
        for w_ in wd.strip("*").split():
            words.append((w_.upper(), gold))
    size = 150
    while True:
        f = font("head", "Bold", size)
        lines, cur, cw = [], [], 0
        for w_, g in words:
            ww = f.getlength(w_)
            if cur and cw + f.getlength(" ") + ww > W - 2 * M:
                lines.append(cur); cur, cw = [], 0
            cw += (f.getlength(" ") if cur else 0) + ww
            cur.append((w_, g))
        if cur:
            lines.append(cur)
        lh = int(size * 1.0)
        if (len(lines) <= 5 and lh * len(lines) < (y1 - y0) * 0.62) or size <= 70:
            break
        size -= 8
    layer = Image.new("RGBA", (W - 2 * M, lh * len(lines) + 30), (0, 0, 0, 0))
    gold_mask = Image.new("L", layer.size, 0)
    d, gm = ImageDraw.Draw(layer), ImageDraw.Draw(gold_mask)
    stroke = _rgb(th.fg) + (255,)
    for i, line in enumerate(lines):
        x = 0
        for w_, g in line:
            if g:
                gm.text((x, i * lh), w_, font=f, fill=255)
            else:
                d.text((x, i * lh), w_, font=f, fill=(0, 0, 0, 0), stroke_width=3, stroke_fill=stroke)
            x += f.getlength(w_ + " ")
    if gold_mask.getbbox():
        layer.alpha_composite(foil_fill(gold_mask, th.foil or ("#bca480",) * 5, period=lh))
    parts = [(layer, 26)]
    if s.get("body"):
        parts.append((body_txt(s["body"], th, 38), 0))
    stack(im, parts, M, y1 - height(parts))


# ── insides ──────────────────────────────────────────────────
def inside_step(im, s, th, ctx):
    y0 = header(im, th, ctx["n"], ctx["total"])
    y1 = footer(im, th, ctx["id"], ctx["credit"], ctx["fine"])
    f = font("head", "Bold", 220)
    mask = Image.new("L", (520, 260), 0)
    ImageDraw.Draw(mask).text((0, -20), f"{ctx['n'] - 1:02d}", font=f, fill=255)
    num = foil_fill(mask, th.foil) if th.foil else Image.new("RGBA", mask.size, _rgb(th.accent) + (255,))
    if not th.foil:
        num.putalpha(mask)
    im.alpha_composite(num, (M - 8, y0 + 50))
    parts = _text_parts(s, th, 88)
    stack(im, parts, M, min(y0 + 320, y1 - height(parts)))


def inside_card(im, s, th, ctx):
    y0 = header(im, th, ctx["n"], ctx["total"])
    y1 = footer(im, th, ctx["id"], ctx["credit"], ctx["fine"])
    pad = 56
    parts = _text_parts(s, th, 80, width=W - 2 * M - 2 * pad, button_w=W - 2 * M - 2 * pad)
    ch = height(parts) + 2 * pad
    cy = y0 + (y1 - y0 - ch) // 2
    fill = rgba(th.fg, 16) if not th.light else rgba("#101010", 12)
    card = shape(W - 2 * M, ch, lambda d, k: d.rounded_rectangle((0, 0, (W - 2 * M) * k - 1, ch * k - 1),
                                                                 radius=28 * k, fill=fill, outline=rgba(th.accent, 140), width=2 * k))
    im.alpha_composite(card, (M, cy))
    ImageDraw.Draw(im).rectangle((M, cy + 40, M + 6, cy + ch - 40), fill=_rgb(th.accent) + (255,))
    stack(im, parts, M + pad, cy + pad)


def inside_centered(im, s, th, ctx):
    y0 = header(im, th, ctx["n"], ctx["total"])
    y1 = footer(im, th, ctx["id"], ctx["credit"], ctx["fine"])
    parts = [(hairline(90, th.accent, 3), 36)] + _text_parts(s, th, 88, center=True) + [(hairline(90, th.accent, 3), 0)]
    stack(im, parts, M, y0 + (y1 - y0 - height(parts)) // 2, center=True)


def _text_parts(s, th, start, width=None, center=False, button_w=None):
    width = width or W - 2 * M
    parts = []
    if s.get("kicker"):
        parts.append((caps(s["kicker"], font("body", "SemiBold", 23), th.accent, 6), 22))
    parts.append((fit_text(s["headline"], "head", "Bold", width, 4, start, 50, line_gap=1.03,
                           align="center" if center else "left", **tl(th)), 20))
    if s.get("body"):
        parts.append((body_txt(s["body"], th, 40, center=center, width=width), 18))
    if s.get("button"):
        parts.append((cta_button(s["button"], button_w or width, th, True), 18))
    if s.get("source"):
        parts.append((text_layer("Source: " + s["source"], font("body", "Medium", 25), width, color=th.accent,
                                 align="center" if center else "left")[0], 0))
    return parts


COVER_FN = {"bignum": cover_bignum, "editorial": cover_editorial, "goldblock": cover_goldblock,
            "banner": cover_banner, "split": cover_split, "question": cover_question,
            "contents": cover_contents, "outline": cover_outline}
INSIDE_FN = {"step": inside_step, "card": inside_card, "centered": inside_centered}


def render(slides: list[dict], look: dict, themes: dict, id_line: str, fine: str, legacy_slide) -> list[Image.Image]:
    """All slides of one carousel in the chosen look. `legacy_slide` is cards.slide (the classic look)."""
    from .cards import photo_info
    if look["cover"] == "story":
        return render_story(slides, id_line, fine)
    out = []
    total = len(slides)
    for n, s in enumerate(slides, 1):
        last = n == total
        f, info = photo_info(s.get("photo"))
        credit = (f'{"Stock photo" if info.get("stock") else "Photo"}: {info.get("by", "")} / Unsplash') if f else None
        kind = look["cover"] if n == 1 else look["inside"]
        fn = COVER_FN.get(kind) if n == 1 else INSIDE_FN.get(kind)
        # photo slides keep the full-bleed photo look except the split cover, which crops the photo itself
        if fn is None or (f and kind != "split"):
            out.append(legacy_slide(s, look["theme"], n if total > 1 else 0, total, fine=fine if last else None))
            continue
        th = themes[look["theme"]]
        im = background(W, H, th, "glow", n).convert("RGBA")
        ctx = {"n": n if total > 1 else 0, "total": total, "id": id_line, "credit": credit,
               "fine": fine if last else None, "all": slides}
        if kind == "split":
            fn(im, s, th, ctx, photo=Image.open(f).convert("RGB") if f else None)
        else:
            fn(im, s, th, ctx)
        out.append(im)
    return out


# ═════════════════════════════════════════════════════════════
# "Story" look (Memo approved this design on Dec 26 2026, from the cash offer carousels in
# queue/2026-12-29 and 2026-12-31): headline at the TOP with a gold second line, slides that
# alternate black and cream, and a visual on every slide built from the slide's own data:
#   compare: {left: [label, value], right: [label, value, tag]}   two price bars
#   rows:    [[label, value], ...]  + callout: [title, sub]        big number rows
#   steps:   [text, ...]                                          numbered cards
#   checks:  [[question, sub], ...]                               checkbox list
#   bubble:  "text message"   (cover)                             a phone-text prop on the photo
#   button:  "theprestige.luxe/offer" + note: "Free. No name needed."   (last slide)
# A slide with none of these is a clean headline + body slide.
# ═════════════════════════════════════════════════════════════
CREAM, INK, GOLD_T, GOLD_BOX, CARD = "#f2eee5", "#0b0b0b", "#c6a66b", "#e2c287", "#ffffff"


class _G:
    """Colors for one story slide ground."""
    def __init__(self, kind):
        self.kind = kind
        dark = kind != "cream"
        self.light = not dark
        self.fg = "#f6f4f0" if dark else "#101010"
        self.body = "#e4e0d8" if dark else "#2a2824"
        self.muted = "#8b887f" if dark else "#6b675f"
        self.accent = GOLD_T if dark else "#a8874c"
        self.bg = INK if dark else CREAM


def _s_header(im, g, n, total):
    lg = logo(44, g.light)
    im.alpha_composite(lg, (64, 52))
    if n:
        c = text_layer(f"{n}/{total}", font("head", "Medium", 28), 120, color=g.fg if g.kind != "cream" else "#3a3833")[0]
        im.alpha_composite(c, (W - 64 - 60, 60))
    return 52 + lg.height + 50


def _s_footer(im, g, id_line, credit, fine):
    y = H - 46
    lines = [(id_line, g.body)] + ([(credit, g.muted)] if credit else [])
    if fine:
        lines = [(fine, g.muted)] + lines
    for t, col in reversed(lines):
        ti, _ = text_layer(t, font("body", "Regular", 20), W - 128, color=col, line_gap=1.22)
        y -= ti.height + 2
        im.alpha_composite(ti, (64, y))
    return y - 30


def _s_head(text, g, size=92, width=W - 128, lines=4):
    return fit_text(text, "head", "Bold", width, lines, size, 54, line_gap=1.0, color=g.fg, gold=g.accent)


def _box(w, h, fill, radius=10, outline=None, dash=False):
    return shape(w, h, lambda d, k: d.rounded_rectangle((0, 0, w * k - 1, h * k - 1), radius=radius * k,
                                                        fill=_rgb(fill) + (255,), outline=outline and _rgb(outline) + (255,),
                                                        width=2 * k if outline else 0))


def _s_compare(s, g, y, bottom):
    (ll, lv), right = s["compare"]["left"], s["compare"]["right"]
    rl, rv = right[0], right[1]
    tag = right[2] if len(right) > 2 else ""
    num = lambda v: float(re.sub(r"[^\d.]", "", v) or 1) * (1000 if v.strip().upper().endswith("K") else 1)
    a, b = num(lv), num(rv)
    bw, gap = (W - 128 - 30) // 2, 30
    hmax = min(560, bottom - y - 40)
    out = Image.new("RGBA", (W - 128, hmax + 10), (0, 0, 0, 0))
    for i, (lab, val, v, fill, fg) in enumerate([(ll, lv, a, "#101010", "#f6f4f0"), (rl, rv, b, GOLD_T, "#101010")]):
        hh = int(hmax * (v / max(a, b)) * (0.92 if i == 1 else 1)) if i == 1 else hmax
        hh = max(hh, 220)
        x = i * (bw + gap)
        bar = _box(bw, hh, fill, 6)
        lt = text_layer(lab, font("body", "Medium", 28), bw - 48, color=fg, line_gap=1.15)[0]
        vt = fit_text(val, "head", "Bold", bw - 48, 2, 62, 40, color=fg, gold=fg)
        hh = max(hh, lt.height + vt.height + 70)
        bar = _box(bw, hh, fill, 6)
        bar.alpha_composite(lt, (24, 24))
        bar.alpha_composite(vt, (24, 34 + lt.height))
        out.alpha_composite(bar, (x, hmax - hh + 10))
        if i == 1 and tag:
            t = text_layer(tag, font("body", "Medium", 26), bw, color="#101010" if g.light else g.fg, align="center")[0]
            ImageDraw.Draw(out).rectangle((x, hmax - hh - 50, x + bw - 1, hmax - hh), outline=_rgb(g.accent) + (255,), width=2)
            out.alpha_composite(t, (x, hmax - hh - 44))
    return out


def _s_rows(s, g, width=W - 128):
    parts = [(hairline(width, rgba(g.accent, 160), 2), 30)]
    for lab, val in s["rows"]:
        row = Image.new("RGBA", (width, 150), (0, 0, 0, 0))
        row.alpha_composite(text_layer(lab, font("body", "Regular", 34), 360, color=g.body, line_gap=1.2)[0], (0, 40))
        f = font("head", "Bold", 108)
        v = text_layer(val, f, width - 380, color=g.fg)[0]
        bb = v.getbbox() or (0, 0, v.width, v.height)
        row.alpha_composite(v, (width - bb[2], 10))
        parts += [(row, 8), (hairline(width, rgba(g.accent, 70), 1), 22)]
    if s.get("callout"):
        title, *sub = s["callout"] if isinstance(s["callout"], list) else [s["callout"]]
        t = text_layer(title, font("head", "Bold", 44), width - 60, color="#101010")[0]
        st = text_layer(sub[0], font("body", "Regular", 28), width - 60, color="#2a2824")[0] if sub else None
        bh = t.height + (st.height + 8 if st else 0) + 50
        box = _box(width, bh, GOLD_BOX, 10)
        box.alpha_composite(t, (30, 24))
        if st:
            box.alpha_composite(st, (30, 30 + t.height))
        parts.append((box, 0))
    return parts


def _s_steps(s, g, width=W - 128):
    parts = []
    styles = [(CARD, "#101010"), ("#101010", "#f6f4f0"), (GOLD_T, "#101010")]
    for i, txt in enumerate(s["steps"]):
        bg, fg = styles[i % 3]
        t = text_layer(txt, font("body", "Medium", 34), width - 150, color=fg, line_gap=1.25)[0]
        bh = max(t.height + 70, 140)
        card = _box(width, bh, bg, 6, outline="#2a2824" if bg == "#101010" and not g.light else None)
        n = text_layer(str(i + 1), font("head", "Bold", 80), 80, color=fg)[0]
        card.alpha_composite(n, (34, (bh - 96) // 2))
        card.alpha_composite(t, (130, (bh - t.height) // 2 + 4))
        parts.append((card, 18))
    return parts


def _s_checks(s, g, width=W - 128):
    parts = [(hairline(width, rgba(g.accent, 120), 2), 26)]
    for q, *sub in s["checks"]:
        row = Image.new("RGBA", (width, 130), (0, 0, 0, 0))
        ImageDraw.Draw(row).rounded_rectangle((0, 12, 44, 56), radius=6, outline=_rgb(g.accent) + (255,), width=3)
        row.alpha_composite(text_layer(q, font("head", "SemiBold", 40), width - 80, color=g.fg)[0], (76, 0))
        if sub:
            row.alpha_composite(text_layer(sub[0], font("body", "Regular", 28), width - 80, color=g.body)[0], (76, 56))
        parts += [(row, 6), (hairline(width, rgba(g.accent, 60), 1), 22)]
    return parts


def _s_button(s, g, width=W - 128):
    t = text_layer(s["button"], font("head", "Bold", 44), width - 140, color="#101010")[0]
    box = _box(width, 120, GOLD_BOX, 8)
    box.alpha_composite(t, (40, (120 - t.height) // 2 + 4))
    ar = text_layer("→", font("head", "Bold", 48), 60, color="#101010")[0]
    box.alpha_composite(ar, (width - 80, (120 - ar.height) // 2 + 2))
    parts = [(box, 22)]
    if s.get("note"):
        parts.append((text_layer(s["note"], font("body", "Regular", 32), width, color=g.body)[0], 0))
    return parts


def _s_bubble(text):
    t = text_layer(text, font("body", "Medium", 44), 600, color="#101010", line_gap=1.18)[0]
    lab = text_layer("Unknown number · now", font("body", "Regular", 24), 600, color="#6b675f")[0]
    w, h = 700, t.height + lab.height + 70
    b = _box(w, h, "#ffffff", 34)
    b.alpha_composite(lab, (40, 26))
    b.alpha_composite(t, (40, 32 + lab.height + 8))
    return b.rotate(4, resample=Image.BICUBIC, expand=True)


def _photo_ground(f):
    from PIL import ImageOps
    im = ImageOps.fit(Image.open(f).convert("RGB"), (W, H), Image.LANCZOS).convert("RGBA")
    ramp = Image.new("L", (1, H))
    ramp.putdata([int(255 * (0.55 if y < H * 0.12 else min(0.93, 0.18 + 0.85 * max(0, (y / H - 0.30)) / 0.45)))
                  for y in range(H)])
    im.paste(Image.new("RGBA", (W, H), (11, 11, 11, 255)), (0, 0), ramp.resize((W, H)))
    return im


def story_slide(s, n, total, ground, id_line, fine, credit=None, photo=None):
    g = _G(ground)
    im = _photo_ground(photo) if ground == "photo" and photo else Image.new("RGBA", (W, H), _rgb(g.bg) + (255,))
    y0 = _s_header(im, g, n, total)
    y1 = _s_footer(im, g, id_line, credit, fine)
    width = W - 128
    first, last = n <= 1, n == total
    if first:
        # cover: optional text-message prop, big headline at the bottom, small swipe line
        if s.get("bubble"):
            im.alpha_composite(_s_bubble(s["bubble"]), (30, y0 + 10))
        elif ground != "photo":
            # no photo, no prop: the slide's line art, large, in the open top half
            from .cards import motif
            ms = 460
            im.alpha_composite(motif(s.get("motif", "house"), ms, g.accent, 6), (W - 64 - ms, y0 + 40))
        parts = [(_s_head(s["headline"], g, 124, width, 5), 22)]
        if s.get("body"):
            parts.append((text_layer(s["body"], font("body", "Medium", 30), width, color=g.fg)[0], 0))
        stack(im, parts, 64, y1 - height(parts))
        return im
    parts = [(_s_head(s["headline"], g, 92 if not last else 104, width), 40)]
    if s.get("compare"):
        parts.append((_s_compare(s, g, y0 + parts[0][0].height + 40, y1 - 160), 26))
    elif s.get("rows"):
        parts += _s_rows(s, g)
    elif s.get("steps"):
        parts += _s_steps(s, g)
    elif s.get("checks"):
        parts += _s_checks(s, g)
    if s.get("body"):
        parts.append((text_layer(s["body"], font("body", "Regular", 36 if not last else 38), width,
                                 color=g.body, gold=g.accent, line_gap=1.3)[0], 18))
    if s.get("button"):
        parts += _s_button(s, g)
    if s.get("source"):
        parts.append((text_layer("Source: " + s["source"], font("body", "Medium", 24), width, color=g.accent)[0], 0))
    # on a photo the text sits low, over the dark part of the fade
    y_end = stack(im, parts, 64, max(y0, y1 - height(parts)) if ground == "photo" else y0)
    # no visual given: fill the open space with the slide's line art so it never looks empty
    if ground != "photo" and not any(k in s for k in ("compare", "rows", "steps", "checks")):
        free = y1 - y_end
        if free > 320:
            from .cards import motif
            ms = min(free - 100, 420)
            mo = motif(s.get("motif", "house"), ms, g.accent, 5)
            im.alpha_composite(mo, (W - 64 - ms, y_end + (free - ms) // 2 + 20))
    return im


def render_story(slides, id_line, fine):
    from .cards import photo_info
    total = len(slides)
    out = []
    for n, s in enumerate(slides, 1):
        f, info = photo_info(s.get("photo"))
        credit = (f'{"Stock photo" if info.get("stock") else "Photo"}: {info.get("by", "")} / Unsplash') if f else None
        if n == 1 or (n == total and f):
            ground = "photo" if f else "dark"
        else:
            ground = "cream" if n % 2 == 0 else "dark"
        out.append(story_slide(s, n if total > 1 else 0, total, ground, id_line, fine if n == total else None, credit, f))
    return out
