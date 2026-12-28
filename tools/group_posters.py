"""Poster look for the Facebook group pictures, matched to theprestige.luxe: one idea, one huge headline, one short line.

  python3 tools/group_posters.py groups/cards/<file>.yaml [out folder]

Reads each post's "poster" block: title (| = line break), line, art (a drawing in ART) or photo (key in assets/photos.yaml),
fine (conditions that must stay beside a number), rows [[big, words], ...] (max 4), bg, ink, at (top|bottom), max (headline px).
Details belong in the caption, not on the picture. Stops with an error when words collide. Still look at every picture."""
import html, sys
from pathlib import Path
import yaml
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
from bot import bold
A = bold.A; PH = yaml.safe_load((ROOT / "assets/photos.yaml").read_text())
e = lambda s: html.escape(str(s or "")).replace("|", "<br>")
CSS = f"""<style>@font-face{{font-family:M;src:url({A}fonts/MonaSans.woff2);font-weight:200 900;font-stretch:75% 125%}}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font:500 40px/1.25 M}}
.bg,.art{{position:absolute;inset:0;width:1080px;height:1350px}}.bg{{background-size:cover;background-position:50% 60%}}
.t{{position:absolute;left:60px;width:960px}}h1{{font-weight:900;font-stretch:75%;line-height:.92;letter-spacing:-.025em;white-space:nowrap;display:inline-block}}
.l{{font:600 46px/1.18 M;letter-spacing:-.01em;margin-top:34px;max-width:900px}}
.r{{display:flex;align-items:center;gap:36px;border-top:3px solid currentColor;padding:20px 0}}.r b{{font:900 112px/.9 M;font-stretch:75%;letter-spacing:-.02em;white-space:nowrap;min-width:270px}}.r span{{font:600 40px/1.15 M}}
.f{{position:absolute;left:60px;right:60px;bottom:40px;display:flex;gap:30px;align-items:center;font:500 20px/1.35 M}}.f img{{width:250px;flex:none}}</style>"""
# Drawings, 1080 x 1350. Flat shapes only.
def tree(x, y, s, rot, c="#0f5a3c", t="#5a2d16"):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-28" y="250" width="56" height="110" fill="{t}"/><path d="M0-330 130-130H70L190 50H110L250 260H-250L-110 50H-190L-70-130H-130Z" fill="{c}"/></g>'
env = lambda x, y, r, w="#fff", l="#101010", seal="": f'<g transform="translate({x} {y}) rotate({r})"><rect x="-360" y="-230" width="720" height="460" rx="14" fill="{w}"/><path d="M-360-216 0 50 360-216" fill="none" stroke="{l}" stroke-width="14" stroke-linejoin="round"/>{seal}</g>'
ART = {
 "tree": tree(560, 925, 1.08, 82, "#0b3d2a") + "".join(f'<path d="M{x} {y}l26-14" stroke="#0b3d2a" stroke-width="9" stroke-linecap="round"/>' for x, y in [(150,1150),(330,1165),(520,1150),(700,1165),(860,1150),(960,1165)]),
 "text": '<g><rect x="60" y="90" width="860" height="330" rx="70" fill="#fff"/><path d="M60 330v150l110-70z" fill="#fff"/><text x="120" y="235" font-family="M" font-weight="700" font-size="66" fill="#101010">Our wire instructions</text><text x="120" y="325" font-family="M" font-weight="700" font-size="66" fill="#101010">changed. Send today.</text></g>',
 "sign": '<rect x="510" y="900" width="60" height="165" fill="#8b8f93"/><rect x="0" y="1060" width="1080" height="290" fill="#101010"/><g transform="translate(540 530) rotate(45) scale(.97)"><rect x="-370" y="-370" width="740" height="740" rx="54" fill="#101010"/><rect x="-350" y="-350" width="700" height="700" rx="42" fill="#ffc400"/><rect x="-326" y="-326" width="652" height="652" rx="28" fill="none" stroke="#101010" stroke-width="13"/></g>',
 "bill": env(560, 885, -8, "#fff", "#101010") + '<g transform="translate(560 885) rotate(-8)"><rect x="20" y="95" width="310" height="96" rx="8" fill="#e5341d"/><text x="175" y="162" text-anchor="middle" font-family="M" font-weight="900" font-size="54" fill="#fff">BILL NO. 2</text></g>',
 "slide": '<g transform="translate(0 40)"><circle cx="860" cy="820" r="105" fill="#ffd23f"/></g><path d="M0 1130H1080V1350H0Z" fill="#101010"/><g transform="translate(0 226) scale(1 .8)"><g stroke-linecap="round" fill="none"><path d="M250 1130V690M410 1130V690" stroke="#fff" stroke-width="26"/><path d="M250 1050H410M250 960H410M250 870H410M250 780H410" stroke="#fff" stroke-width="20"/><path d="M410 720C590 730 600 1080 820 1100H930" stroke="#1746d1" stroke-width="74"/></g><path d="M200 700 330 580 460 700Z" fill="#1746d1"/></g>',
 "trolley": '<path d="M0 1150H1080" stroke="#101010" stroke-width="16"/><path d="M430 690 560 590M690 690 560 590" stroke="#101010" stroke-width="12"/><rect x="90" y="690" width="900" height="56" rx="28" fill="#101010"/><rect x="120" y="740" width="840" height="330" rx="26" fill="#d92b1c"/><rect x="120" y="940" width="840" height="34" fill="#ffd23f"/>' + "".join(f'<rect x="{x}" y="780" width="118" height="130" rx="10" fill="#fff"/>' for x in (160, 304, 448, 592, 800)) + "".join(f'<circle cx="{x}" cy="1085" r="62" fill="#101010"/><circle cx="{x}" cy="1085" r="24" fill="#fff"/>' for x in (280, 800)),
 "ring": '<rect x="60" y="960" width="960" height="130" rx="65" fill="#ffffff2e"/><path d="M125 960H828V1090H125A65 65 0 0 1 125 960Z" fill="#3ddc97"/><path d="M828 930V1120" stroke="#fff" stroke-width="10"/><text x="110" y="1045" font-family="M" font-weight="700" font-size="46" fill="#101010">What you still owe</text>',
 "road": '<g transform="translate(0 50)"><rect x="0" y="700" width="1080" height="430" fill="#2a2a2c"/><rect x="0" y="700" width="1080" height="96" fill="#19b36b"/><rect x="0" y="1034" width="1080" height="96" fill="#19b36b"/><path d="M0 806H1080M0 1024H1080" stroke="#fff" stroke-width="10"/><path d="M0 908H1080M0 922H1080" stroke="#ffc400" stroke-width="6"/>' + "".join(f'<g transform="translate({x} {y}) scale({s} 1)" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"><circle cx="-38" cy="14" r="22"/><circle cx="38" cy="14" r="22"/><path d="M-38 14-14-20H24L38 14M-14-20 4 14 24-20M-38 14H4M24-20 20-32H34M-22-22H-6"/></g>' for x, y, s in [(200,748,-1),(640,748,-1),(440,1080,1),(880,1080,1)]) + '<g><rect x="250" y="832" width="170" height="60" rx="20" fill="#ff5a3c"/><rect x="290" y="840" width="82" height="44" rx="10" fill="#101010"/><rect x="700" y="944" width="170" height="60" rx="20" fill="#fff"/><rect x="746" y="952" width="82" height="44" rx="10" fill="#101010"/></g></g>',
 "mailbox": '<g transform="translate(60 283) scale(.75)"><rect x="560" y="900" width="70" height="230" fill="#101010"/><path d="M280 920V730a130 130 0 0 1 130-130H790a130 130 0 0 1 130 130V920Z" fill="#101010"/><path d="M280 920V730a130 130 0 0 1 260 0V920Z" fill="#fff"/><path d="M312 890V735a98 98 0 0 1 196 0V890Z" fill="#101010"/><g transform="translate(330 800) rotate(-6)"><rect x="-190" y="-70" width="330" height="190" rx="8" fill="#fff" stroke="#101010" stroke-width="10"/><path d="M-190-66-25 50 140-66" fill="none" stroke="#101010" stroke-width="10"/></g><path d="M760 760V540h130v80H790V760Z" fill="#e5341d"/></g><path d="M0 1130H1080" stroke="#101010" stroke-width="16"/>',
 "pier": '<circle cx="770" cy="760" r="210" fill="#ff8a3c"/><rect y="940" width="1080" height="410" fill="#07304a"/><path d="M620 975H920M660 1015H880M700 1055H840" stroke="#ff8a3c" stroke-width="14" stroke-linecap="round"/><rect y="850" width="760" height="38" fill="#101010"/><path d="M0 806H750" stroke="#101010" stroke-width="9"/>' + "".join(f'<path d="M{x} 806V850" stroke="#101010" stroke-width="9"/>' for x in range(20, 760, 73)) + "".join(f'<rect x="{x}" y="880" width="28" height="{h}" fill="#101010"/>' for x, h in ((40,270),(220,240),(400,210),(580,180),(712,160))) + '<path d="M560 806V700H700V806ZM535 706 630 630 725 706Z" fill="#101010"/><rect x="600" y="735" width="56" height="42" fill="#ffd23f"/>',
}
def page(p):
    s = p["poster"]; ink = s.get("ink", "#fff"); ph = PH.get(s.get("photo") or ""); at = s.get("at", "top")
    shade = s.get("shade") or "linear-gradient(#0000 18%,#0007 48%,#000c 78%)" if at == "bottom" else "linear-gradient(#000b,#0005 45%,#000c)"
    bg = f'background-image:{shade},url({A}photos/{s["photo"]}.jpg);background-position:50% {s.get("py", 60)}%' if ph else f'background:{s.get("bg", "#101010")}'
    rows = "".join(f'<div class="r"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in s.get("rows", []))
    cr = f'{"Stock photo" if ph.get("stock") else "Photo"}: {ph["by"]} / Unsplash. ' if ph else ""
    adv = "Education only, not legal, tax or lending advice. " if p["group"] == "homebuyer" else "General info only; details can change. "
    fine = f'{e(s.get("fine"))} ' if s.get("fine") else ""
    logo = "white" if s.get("foot", ink) == "#fff" else "black"
    pos = f'top:{s.get("y", 70)}px' if at == "top" else "bottom:190px"
    ta = "text-align:center;" if s.get("center") else ""
    art = f'<svg class="art" viewBox="0 0 1080 1350">{ART[s["art"]]}</svg>' if s.get("art") else ""
    return f'<div class="bg" style="{bg}"></div>{s.get("extra", "")}{art}<div class="t" style="{pos};color:{ink};{ta}"><h1 data-max="{s.get("max", 300)}" data-w="{s.get("w", 960)}">{e(s["title"])}</h1>' + (f'<p class="l">{e(s["line"])}</p>' if s.get("line") else "") + (f'<div style="margin-top:44px">{rows}</div>' if rows else "") + (f'</div><p style="position:absolute;left:60px;top:1105px;font:700 46px M;color:#fff">{e(s["over"])}</p><div>' if s.get("over") else "") + f'</div><div class="f" style="color:{s.get("foot", ink)}"><img src="{A}logos/cobrand-{logo}.png"><div>{fine}{e(p["source"])} {cr}{adv}{bold.ID_LINE}. Equal Housing Opportunity.</div></div>'
FIT = """async()=>{await document.fonts.ready;const h=document.querySelector('h1');let z=+h.dataset.max;h.style.fontSize=z+'px';while(h.offsetWidth>+h.dataset.w&&z>60)h.style.fontSize=(z-=2)+'px';
const t=document.querySelector('.t').getBoundingClientRect(),f=document.querySelector('.f').getBoundingClientRect();return [z,t.top,t.bottom,f.top,f.height]}"""
def main(f, out=None):
    from playwright.sync_api import sync_playwright
    ps = [p for p in yaml.safe_load(Path(f).read_text()) if p.get("poster")]; out = Path(out or ROOT / "groups/cards/media"); out.mkdir(parents=True, exist_ok=True); bad = 0
    tmp = ROOT / "groups/cards/.t.html"
    with sync_playwright() as w:
        try: b = w.chromium.launch()
        except Exception: b = w.chromium.launch(channel="chrome")
        g = b.new_page(viewport=dict(width=1080, height=1350))
        for p in ps:
            tmp.write_text("<!doctype html><meta charset=utf-8>" + CSS + "<body>" + page(p)); g.goto(tmp.as_uri()); g.wait_for_timeout(200); r = g.evaluate(FIT)
            if r[2] > r[3] - 10 or r[1] < 40: bad += 1; print("TOO LONG:", p["day"], p["group"], [round(x) for x in r])
            g.screenshot(path=str(out / f'{p["day"]}-{p["group"]}.jpg'), type="jpeg", quality=93)
        b.close()
    tmp.unlink(missing_ok=True); print(len(ps), "drawn,", bad, "too long"); sys.exit(bool(bad))
if __name__ == "__main__": main(*sys.argv[1:3])
