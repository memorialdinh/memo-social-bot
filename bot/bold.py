"""The "bold" look (Memo, Dec 26 2026): "Going forward I want this design and graphics to post on prestige's pages and
some on my memotherealtor and personal page as well as linkedin, mix it with my headshot here and there."

One real-life object on the cover (a text message, a contract, a notice, a stamp, a street sign), a huge headline, then
black and cream slides with one visual each. Made from an item's `prestige_slides`, drawn as web pages and photographed
with Chrome.

WHERE IT GOES (the mix Memo approved the same day)
- Both Prestige pages: every carousel, logo only, never the headshot.
- His own pages (Memotherealtor Instagram + Facebook, his LinkedIn): ONE of the day's two carousels, c1 on even days and
  c2 on odd days (own_slot). The other stays the Canva photo carousel, so the two looks can be compared.
- Headshot: on about half of those, his own pages only (with_headshot). A YAML can force it with `headshot: true/false`,
  and force or skip the look on his own pages with `own_look: bold` / `own_look: canva`.
Logged as template "bold" or "bold_headshot" in data/posts.csv, next to "carousel" for Canva.
If Chrome isn't available, cards.py falls back to bot/prestige_looks.py, so nothing is ever missing.

  python -m bot.bold --slot 2027-01-03     which slot is the new look on his own pages that day
  python -m bot.bold --redo 2027-01-03 c1  draw one item again
"""
from __future__ import annotations

import html
import re
import sys
import tempfile
from datetime import date
from pathlib import Path

from .common import ASSETS, CFG, ROOT, load_items

B = CFG["brand"]
ID_LINE = f'{B["name"]} · {B["team"]} · {B["brokerage"]} · DRE #{B["dre"]}'
FINE = ("General info only, not legal, tax or lending advice. Not intended to solicit homes already listed. "
        "Verify with the official source. Equal Housing Opportunity.")
AGENT_FINE = ("Example math only. Subject to Epique's current plan terms and eligibility. No income is guaranteed. "
              "Memo Dinh sponsors agents at Epique Realty.")
OWN = ("instagram", "facebook", "linkedin")
A = ASSETS.resolve().as_uri() + "/"

CSS = f"""@font-face{{font-family:SG;src:url({A}fonts/SpaceGrotesk.ttf);font-weight:300 700}}
@font-face{{font-family:IN;src:url({A}fonts/Inter.ttf);font-weight:100 900}}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1350px;overflow:hidden;font-family:IN;color:#fff;background:#0b0b0b;position:relative}}
.fill{{position:absolute;inset:0;background-size:cover;background-position:center}}
.logo{{position:absolute;left:64px;top:54px;width:460px}}.n{{position:absolute;right:64px;top:66px;font:600 28px SG;color:#d9bd8b}}
.ft{{position:absolute;left:64px;right:64px;bottom:40px;font:500 21px/1.4 IN;color:#cfcac1}}.ft small{{display:block;font-size:20px;color:#aaa59c;margin-bottom:8px}}
.ft .sub{{display:block;font-size:28px;color:#fff;font-weight:600;margin-bottom:6px}}
h1{{font:700 130px/.96 SG;letter-spacing:-.045em;text-wrap:balance;overflow-wrap:break-word}}h1 b{{color:#e2c286;font-weight:700}}
p{{font:500 38px/1.34 IN}}.src{{font:600 25px/1.35 IN;color:#d9bd8b}}
.btn{{background:#e2c286;color:#101010;font:700 48px SG;padding:32px 38px;display:flex;justify-content:space-between;border-radius:8px;white-space:nowrap}}
.lt{{background:#f3eee5;color:#101010}}.lt .ft{{color:#4d4a45}}.lt .ft small{{color:#6b675f}}.lt .n,.lt .src{{color:#7a5f31}}.lt .ft .sub{{color:#101010}}.lt h1 b{{color:#94703a}}
.gold{{background:#d3b27a;color:#101010}}.gold .ft,.gold .n,.gold .ft small,.gold .ft .sub{{color:#26211a}}.gold h1 b{{color:#fff}}
.box{{position:absolute;left:64px;right:64px;top:190px;bottom:150px;display:flex;flex-direction:column;gap:34px}}
.box h1{{font-size:108px}}.row{{border-top:2px solid #55504a;padding:26px 0;display:flex;justify-content:space-between;align-items:center;gap:30px}}
.row p{{flex:1}}.row .v{{font:700 84px/1 SG;letter-spacing:-.05em;text-align:right;max-width:62%}}.lt .row{{border-color:#cfc6b6}}
.step{{border-radius:12px;padding:30px 36px;display:flex;gap:32px;align-items:center;min-height:150px}}.step i{{font:700 92px/1 SG;font-style:normal;width:72px;flex:none;letter-spacing:-.05em}}
.ck{{border-top:2px solid #55504a;padding:24px 0;display:flex;gap:30px}}.lt .ck{{border-color:#cfc6b6}}.ck i{{width:54px;height:54px;border:5px solid #e2c286;border-radius:8px;flex:none;margin-top:4px}}.lt .ck i{{border-color:#94703a}}
.ck b{{display:block;font:700 46px/1.15 SG;letter-spacing:-.02em}}.ck p{{font-size:32px;opacity:.82;margin-top:4px}}
.cmp{{display:flex;gap:36px;align-items:flex-end;height:440px}}.cmp div{{flex:1;border-radius:12px 12px 0 0;padding:32px}}.cmp p{{font-size:32px}}.cmp b{{display:block;font:700 72px/1.02 SG;letter-spacing:-.04em;margin-top:10px}}
.call{{background:#e2c286;color:#101010;border-radius:10px;padding:32px 38px}}.call b{{display:block;font:700 54px/1.06 SG;letter-spacing:-.03em}}.call p{{font-size:33px;margin-top:10px}}
.pp{{position:absolute;background:#fbf9f3;color:#222;box-shadow:0 40px 90px #000a;left:90px;top:200px;width:880px;min-height:430px;padding:42px 58px 40px}}
.pp .t{{font:700 38px SG;margin-bottom:6px;text-transform:uppercase}}.pp .r{{display:flex;justify-content:space-between;gap:24px;font:600 38px/1.2 IN;padding:15px 0;border-bottom:2px solid #ddd7ca}}
.pp .bar{{height:15px;background:#d6d1c6;border-radius:8px;margin:20px 0}}.pp .hl{{display:inline-block;background:#ffd84d;padding:4px 14px;margin-left:-14px;font:800 62px/1.2 IN}}
.pp .c{{display:flex;align-items:center;gap:24px;font:700 44px/1.1 SG;letter-spacing:-.02em;padding:13px 0;border-bottom:2px solid #ddd7ca}}.pp .c i{{width:44px;height:44px;border:5px solid #94703a;border-radius:7px;flex:none}}
.st{{position:absolute;right:26px;bottom:44px;border:12px solid #d5281f;color:#d5281f;background:#fffffff0;border-radius:18px;padding:4px 32px;font:700 104px/1.1 SG;letter-spacing:-.02em;transform:rotate(-7deg);white-space:nowrap}}
.bb{{position:absolute;background:#fff;color:#111;border-radius:44px 44px 44px 10px;box-shadow:0 30px 80px #0009;left:64px;top:200px;width:840px;padding:38px 46px;transform:rotate(-2.5deg)}}
.sg{{position:absolute;left:100px;top:205px;width:880px;transform:rotate(-2deg);background:#0a6b45;border:9px solid #fff;outline:9px solid #0a6b45;border-radius:34px;padding:50px 40px;text-align:center;box-shadow:0 40px 90px #000a;color:#fff}}"""

FIT = """()=>{const q=(s)=>document.querySelector(s),box=q('.box'),cv=q('.cv');
 if(box){const h=box.querySelector('h1');let k=108;while(box.scrollHeight>box.clientHeight+2&&k>62){k-=4;h.style.fontSize=k+'px'}
  const el=[...box.querySelectorAll('h1,p,b,i,.v,.src,.btn')],bs=el.map(e=>parseFloat(getComputedStyle(e).fontSize)),pd=[...box.querySelectorAll('.row,.ck,.step')],
   set=(m)=>{el.forEach((e,i)=>{if(e.tagName!='B'||!e.closest('h1'))e.style.fontSize=bs[i]*m+'px'});pd.forEach(e=>{e.style.paddingTop=e.style.paddingBottom=26*m*(m>1?1.15:1)+'px'})},
   bad=()=>box.scrollHeight>box.clientHeight+2||[...box.querySelectorAll('h1,.v,.btn,.cmp div,.row')].some(e=>e.scrollWidth>e.clientWidth+2)||[...box.querySelectorAll('.btn')].some(e=>e.offsetHeight>e.firstChild.offsetHeight*2.4+60);
  let z=1;while(bad()&&z>.6){z-=.03;set(z)}
  const top=box.dataset.max?+box.dataset.max:1.5;while(z>=1&&z<top){set(z+.04);if(bad()){set(z);break}z+=.04}}
 if(cv){const h=cv.querySelector('h1'),pr=q('.prop'),lim=pr?pr.getBoundingClientRect().bottom+34:190;let k=parseInt(getComputedStyle(h).fontSize);
  const wide=()=>h.scrollWidth>h.clientWidth+2;while((cv.getBoundingClientRect().top<lim||wide())&&k>58){k-=4;h.style.fontSize=k+'px'}}
 return document.fonts.ready.then(()=>true)}"""


def esc(s) -> str:
    return html.escape(str(s or ""), quote=False)


def gold(s) -> str:
    t = re.sub(r"\*(.+?)\*", r"<b>\1</b>", esc(s))
    # never break "short-term" or "1-4" in the middle
    return re.sub(r"(?<![\w/.-])(\w{1,9}-\w{1,10})(?![\w/-])", r'<span style="white-space:nowrap">\1</span>', t)


# ── covers ───────────────────────────────────────────────────
def _lines(k: int) -> str:
    return "".join(f'<div class="bar" style="width:{w}%"></div>' for w in (92, 74, 84)[:k])


def _paper(p: dict, stamp=None, rot=-3) -> str:
    x = f'<div class="t">{esc(p.get("title"))}</div>'
    body = ""
    if p.get("label") or p.get("value"):
        body += f'<p style="font-size:33px;color:#555;margin-top:18px">{esc(p.get("label"))}</p><div style="font:700 54px/1.2 SG;letter-spacing:-.03em">{esc(p.get("value"))}</div>'
    if p.get("mark"):
        body += f'<div class="hl">{esc(p["mark"])}</div>'
    for r in (p.get("rows") or [])[:4]:
        r = r if isinstance(r, list) else [r, ""]
        body += f'<div class="r"><span>{esc(r[0])}</span><span style="text-align:right">{esc(r[1] if len(r) > 1 else "")}</span></div>'
    for c in (p.get("checks") or [])[:5]:
        body += f'<div class="c"><i></i>{esc(c[0] if isinstance(c, list) else c)}</div>'
    few = len(p.get("rows") or p.get("checks") or [1] * 9) < 4
    if p.get("rows") or p.get("checks"):
        size = ";min-height:0;" + ("zoom:1.12;width:786px;left:80px;top:180px" if few else "")
    else:
        size = ""
    if not p.get("rows") and not p.get("checks"):
        body = _lines(1) + body + _lines(3 if stamp else 2)
    return f'<div class="prop pp" style="transform:rotate({rot}deg){size}">{x}{body}{f"<div class=st>{esc(stamp)}</div>" if stamp else ""}</div>'


def _prop(slides: list[dict], seed: int) -> str:
    """The object on the cover. The writer names one; otherwise it's built from the first slide that has facts to show."""
    c = slides[0]
    if c.get("bubble"):
        b = c["bubble"] if isinstance(c["bubble"], dict) else {"text": c["bubble"]}
        t = str(b.get("text", ""))
        who = "Unknown number · now" if "from" not in b else b["from"]
        foot = f'<div style="font:700 27px IN;color:#c22a22;margin-top:16px">{esc(b["foot"])}</div>' if b.get("foot") else ""
        return (f'<div class="prop bb"><div style="font:600 27px IN;color:#77736c;margin-bottom:12px">{esc(who)}</div>'
                f'<div style="font:600 {50 if len(t) > 55 else 64}px/1.24 IN">{esc(t)}</div>{foot}</div>')
    if c.get("sign"):
        s = c["sign"] if isinstance(c["sign"], list) else [c["sign"]]
        return (f'<div class="prop sg"><div style="font:700 {104 if len(s[0]) < 13 else 82}px/1 SG;letter-spacing:-.03em">{esc(s[0])}</div>'
                f'<div style="font:600 56px/1 SG;margin-top:22px">{esc(s[1] if len(s) > 1 else "CITY LIMIT")}</div></div>')
    rot = (-3, 2.5, -4)[seed % 3]
    if c.get("paper"):
        return _paper(c["paper"], c.get("stamp"), rot)
    for s in slides[1:]:
        src = re.split(r"[,;(]", str(s.get("source") or ""))[0].strip()
        if s.get("rows"):
            return _paper({"title": src or "The numbers", "rows": s["rows"][:3]}, c.get("stamp"), rot)
        if s.get("checks"):
            return _paper({"title": "Before you decide", "checks": s["checks"][:4]}, c.get("stamp"), rot)
        if s.get("compare"):
            v = s["compare"]
            return _paper({"title": src or "Side by side", "rows": [v["left"][:2], v["right"][:2]]}, c.get("stamp"), rot)
        if s.get("steps"):
            return _paper({"title": "How it works", "checks": s["steps"][:3]}, c.get("stamp"), rot)
    return ""


def _photo(key, shade: str) -> tuple[str, str]:
    from .cards import photo_info
    f, info = photo_info(key)
    if not f:
        return "", ""
    return (f'<div class="fill" style="background-image:url({f.resolve().as_uri()})"></div><div class="fill" style="background:{shade}"></div>',
            f'{"Stock photo" if info.get("stock") else "Photo"}: {info.get("by", "")} / Unsplash')


ME = (f'<img src="{A}headshots/memo.png" style="position:absolute;right:-150px;bottom:0;width:830px;filter:drop-shadow(0 20px 60px #000b)">'
      '<div class="fill" style="top:auto;height:330px;background:linear-gradient(#0b0b0b00,#0b0b0be8 62%,#0b0b0b)"></div>'
      '<div style="position:absolute;left:0;bottom:0;width:900px;height:900px;background:radial-gradient(ellipse 100% 100% at 0% 100%,#0b0b0bf5 45%,#0b0b0b00 88%)"></div>')


def _page(body, cls, n, total, small="", sub="") -> str:
    lg = "black" if cls in ("lt", "gold") else "gold"
    ft = (f'<span class="sub">{esc(sub)}</span>' if sub else "") + (f"<small>{esc(small)}</small>" if small else "")
    num = f'<div class="n">{n}/{total}</div>' if total > 1 else ""
    return (f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body class="{cls}">{body}<img class="logo" src="{A}logos/cobrand-{lg}.png">{num}'
            f'<div class="ft">{ft}{esc(ID_LINE)}</div>')


def cover(slides, total, me, seed, fine="") -> str:
    s = slides[0]
    pic, credit = _photo(s.get("photo"), "linear-gradient(#0b0b0bf2 0,#0b0b0b99 14%,#0b0b0b40 34%,#0b0b0bd0 60%,#0b0b0b 78%)")
    cls = "" if me or pic else ("", "lt", "", "gold")[seed % 4]      # dark most often; cream and gold keep the grid from looking the same
    glow = "" if pic or cls else f'<div class="fill" style="background:radial-gradient(circle at {(70, 30, 50)[seed % 3]}% 42%,#4a3d29,#0b0b0b 66%)"></div>'
    prop = _prop(slides, seed)
    sub = str(s.get("body") or "")
    long = len(sub) > 62
    para = f'<p style="font-size:{31 if me else 36}px;margin-top:22px;{"" if cls else "color:#e9e4da"}">{esc(sub)}</p>' if long else ""
    small = " ".join(x for x in (("Illustration." if prop and "bb" not in prop else ""), f'Source: {s["source"]}.' if s.get("source") else "", credit, fine) if x)
    low = 118 + (40 if small else 0) + (30 if len(small) > 95 else 0) + (44 if sub and not long else 0)
    if me:
        inner = f'<div style="position:absolute;inset:0;transform:scale(.86);transform-origin:0 200px">{prop}</div>'
        text = f'<div class="cv" style="position:absolute;left:64px;bottom:{low}px;width:570px"><h1 style="font-size:98px;text-shadow:0 4px 30px #000c">{gold(s["headline"])}</h1>{para}</div>'
        return _page(pic + glow + ME + inner + text, "", 1, total, small, "" if long else sub)
    text = f'<div class="cv" style="position:absolute;left:64px;right:64px;bottom:{low}px"><h1>{gold(s["headline"])}</h1>{para}</div>'
    return _page(pic + glow + prop + text, cls, 1, total, small, "" if long else sub)


# ── the other slides ─────────────────────────────────────────
def inside(s, n, total, cls, me=False, fine="", pic="", credit="") -> str:
    b = f'<h1>{gold(s.get("headline"))}</h1>'
    if s.get("compare"):
        v = s["compare"]
        L, Rr = v["left"], v["right"]
        tag = f'<span style="position:absolute;right:20px;top:-46px;font:700 32px SG;color:{"#7a5f31" if cls == "lt" else "#e2c286"}">{esc(Rr[2])}</span>' if len(Rr) > 2 else ""
        dark = "#101010;color:#fff" if cls == "lt" else "#f3eee5;color:#101010"
        b += (f'<div class="cmp"><div style="height:100%;background:{dark}"><p>{esc(L[0])}</p><b>{esc(L[1])}</b></div>'
              f'<div style="height:86%;position:relative;background:#c9a76a;color:#101010">{tag}<p>{esc(Rr[0])}</p><b>{esc(Rr[1])}</b></div></div>')
    if s.get("rows"):
        rows = s["rows"][:5]
        lens = max(len(str(r[1])) for r in rows)
        fs = 96 if lens < 8 else 72 if lens < 12 else 48
        b += "<div>" + "".join(f'<div class="row"><p>{esc(r[0])}</p><div class="v" style="font-size:{fs}px">{esc(r[1])}</div></div>' for r in rows) + "</div>"
    if s.get("steps"):
        pal = (("#fff", "#101010"), ("#101010", "#fff"), ("#c9a76a", "#101010")) if cls == "lt" else (("#f3eee5", "#101010"), ("#2a2620", "#fff"), ("#c9a76a", "#101010"))
        b += '<div style="display:flex;flex-direction:column;gap:22px">' + "".join(
            f'<div class="step" style="background:{pal[i % 3][0]};color:{pal[i % 3][1]}"><i>{i + 1}</i><p>{esc(t)}</p></div>' for i, t in enumerate(s["steps"][:5])) + "</div>"
    if s.get("checks"):
        b += "<div>" + "".join(f'<div class="ck"><i></i><div><b>{esc(c[0] if isinstance(c, list) else c)}</b>{f"<p>{esc(c[1])}</p>" if isinstance(c, list) and len(c) > 1 and c[1] else ""}</div></div>' for c in s["checks"][:5]) + "</div>"
    if s.get("callout"):
        k = s["callout"] if isinstance(s["callout"], list) else [s["callout"]]
        b += f'<div class="call"><b>{esc(k[0])}</b>{f"<p>{esc(k[1])}</p>" if len(k) > 1 else ""}</div>'
    plain = not any(s.get(k) for k in ("compare", "rows", "steps", "checks", "callout"))
    wide = "width:560px" if me else ""
    if s.get("body"):
        b += f'<p style="font-size:{(38 if me else 46) if plain else 36}px;{wide}">{gold(s["body"])}</p>'
    if s.get("source") and me:
        b += f'<div class="src" style="{wide}">Source: {esc(s["source"])}</div>'
    if s.get("button"):
        b += f'<div style="{"width:650px;margin-top:auto" if me else ""}"><div class="btn" style="{"background:#101010;color:#e2c286" if cls == "lt" else ""};{"font-size:40px;padding:28px 30px" if me or len(s["button"]) > 27 else ""}"><span>{esc(s["button"])}</span><span>→</span></div>' \
             + (f'<p style="font-size:32px;margin-top:16px">{esc(s["note"])}</p>' if s.get("note") else "") + "</div>"
    if s.get("source") and not me:
        b += f'<div class="src">Source: {esc(s["source"])}</div>'
    pad = "" if not fine else ' style="bottom:200px"'
    glow = '<div class="fill" style="background:radial-gradient(circle at 70% 42%,#4a3d29,#0b0b0b 66%)"></div>' if me else ""
    return _page(pic + glow + (ME if me else "") + f'<div class="box"{pad}{" data-max=1.12" if me else ""}>{b}</div>', cls, n, total, " ".join(x for x in (fine, credit) if x))


def pages(slides, me=False, seed=0, agent=False, fine=None) -> list[str]:
    # an item can set its own last-slide disclaimer with `fine:` (e.g. a lending topic needs "Not a commitment to lend.")
    fine, total = (fine or (AGENT_FINE if agent else FINE)), len(slides)
    if total == 1:
        return [cover(slides, 1, me, seed, fine)]
    out = [cover(slides, total, me, seed)]
    for i, s in enumerate(slides[1:], 2):
        last = i == total
        cls = "lt" if i % 2 == 0 and not last else ""
        pic, credit = _photo(s.get("photo") or (slides[0].get("photo") if last and not me else None),
                             "linear-gradient(#0b0b0bf5 0,#0b0b0bc4 22%,#0b0b0bc0 50%,#0b0b0b 88%)")
        if pic:
            cls = ""
        out.append(inside(s, i, total, cls, me and last, fine if last else "", pic, credit))
    return out


def shoot(htmls: list[str], outs: list[Path]) -> None:
    from playwright.sync_api import sync_playwright   # imported here so the bot still runs without it
    with sync_playwright() as p, tempfile.TemporaryDirectory() as td:
        br = p.chromium.launch(channel="chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
        g = br.new_page(viewport={"width": 1080, "height": 1350})
        for i, (h, o) in enumerate(zip(htmls, outs)):
            f = Path(td) / f"{i}.html"
            f.write_text(h, encoding="utf-8")
            g.goto(f.as_uri())
            g.evaluate("()=>document.fonts.ready.then(()=>true)")
            g.evaluate(FIT)
            o.parent.mkdir(parents=True, exist_ok=True)
            g.screenshot(path=str(o), type="jpeg", quality=92)
        br.close()


# ── the mix ──────────────────────────────────────────────────
OFFER_DAYS = {"2026-12-29", "2026-12-31", "2027-01-01", "2027-01-04", "2027-01-07", "2027-01-10", "2027-01-13", "2027-01-16"}


def own_slot(day: date) -> str:
    if day.isoformat() in OFFER_DAYS:              # c1 is already a finished post in this look
        return "c1"
    return "c1" if day.toordinal() % 2 == 0 else "c2"


def with_headshot(item) -> bool:
    if "headshot" in item.d:
        return bool(item.d["headshot"])
    return item.day.toordinal() % 4 in (0, 1)      # every other one, so both c1 and c2 get it


def _seed(item) -> int:
    return item.day.toordinal() * 3 + ord(item.id[-1])


def draw(item, suffix: str, me: bool) -> list[str]:
    slides = item.d["prestige_slides"]
    rels = [f"queue/{item.day}/media/{item.id}-{suffix}-{n}.jpg" for n in range(1, len(slides) + 1)]
    shoot(pages(slides, me, _seed(item), item.track == "agent_attraction", item.d.get("fine")), [ROOT / r for r in rels])
    return rels


def own_media(item, force=False) -> list[str]:
    """Put the new look on his own pages when it's this item's turn. The Canva slides stay on file in `media_canva`."""
    d = item.d
    want = d.get("own_look") or ("bold" if item.id == own_slot(item.day) else "canva")
    if want != "bold" or not item.is_carousel or len(d.get("prestige_slides") or []) < 3:
        return []
    if (d.get("status") or {}) or (d.get("own_drawn") and not force):
        return []                                  # already posting, or already done
    me = with_headshot(item)
    rels = draw(item, "bold", me)
    if d["media"].get("instagram") and not d.get("own_drawn"):
        d["media_canva"] = {k: v for k, v in d["media"].items() if k in OWN}
    for p in OWN:
        if p in item.platforms():
            d["media"][p] = list(rels)
            d.setdefault("rendered", {})[p] = {"template": "bold_headshot" if me else "bold", "theme": "noir"}
    d["own_drawn"] = True
    item.save()
    return rels


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--slot"]:
        dd = date.fromisoformat(a[1])
        print(own_slot(dd))
    elif a[:1] == ["--redo"]:
        for it in load_items():
            if str(it.day) == a[1] and it.id in a[2:]:
                it.d["media"]["prestige"] = draw(it, "prestige", False)
                it.save()
                own_media(it, True)
                print("redrawn", a[1], it.id)
