"""Local bulletins for Memo's three Facebook groups (look approved by Memo, Dec 26 2026). One 1080x1350 picture per post.

  python3 tools/group_cards.py groups/cards/<file>.yaml      -> groups/cards/media/<day>-<group>.jpg + captions in the YAML

YAML: a list of posts: day, group (longbeach|southbay|homebuyer), layout, tag, title (use | for a line break), question,
source, caption, optional out (file name instead of the group, for a page version), optional photo (a key in assets/photos.yaml; the credit prints by itself), plus the layout's fields:
  events   events: [{d: "JAN 16", t: name, p: "10 AM, place"}] (max 3)   needs photo
  update   body: one bold line; more: 1-3 sentences; big: optional short fact in the box ("50 meters")
  sign     place: city; facts: [{l: When, v: "8 PM to 6 AM"}] (2); more: 1-2 sentences   needs photo
  numbers  sub: one line; cells: [{l, v, n}] (4); more: "What it means: ..."
  chat     bubbles: [text, ...] (max 3, left/right by turn); title; more: 1-2 sentences; button: short link   needs photo
  plan     events: [{d: "SAT 10 AM", t: name, p: place}] (2); more: 1-2 sentences; button: short link   needs photo
  compare  sub: one line; cells: [{l, v, n}] (2, second is the new one); more: 1-3 sentences
The script stops with an error if text runs into the footer. Still look at every picture."""
import html, sys
from pathlib import Path
import yaml
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
from bot import bold
A = bold.A; PH = yaml.safe_load((ROOT / "assets/photos.yaml").read_text())
LOOK = {"longbeach": dict(a="#ff5a3c", on="#fff", pale="#fff6ee", ink="#1b1210", q="#b8301a", hi="#ffd9cf", chip="#fff", dark="#ff5a3c", dink="#101010"),
        "southbay": dict(a="#0f5f8c", on="#fff", pale="#eaf4f8", ink="#0d2230", q="#0f5f8c", hi="#ffc81f", chip="#ffc81f", dark="#0f5f8c", dink="#fff"),
        "homebuyer": dict(a="#0e3b2e", on="#fff", pale="#f4f1e6", ink="#0e3b2e", q="#0e3b2e", hi="#bfe8c9", chip="#bfe8c9", dark="#0e3b2e", dink="#fff")}
CSS = f"""<style>@font-face{{font-family:SG;src:url({A}fonts/SpaceGrotesk.ttf);font-weight:300 700}}@font-face{{font-family:IN;src:url({A}fonts/Inter.ttf);font-weight:100 900}}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:IN}}
.ph{{position:absolute;left:0;right:0;top:0;background-size:cover;background-position:50% 60%}}.tag{{position:absolute;left:60px;top:56px;font:700 30px SG;padding:14px 24px;border-radius:99px}}
h1{{font:700 150px/.92 SG;letter-spacing:-.05em}}.main{{position:absolute;left:60px;right:60px}}
.ev{{display:flex;align-items:center;gap:34px;padding:16px 0;border-top:2px solid #0002}}.ev:first-child{{border:0}}.d{{width:132px;height:124px;border-radius:16px;flex:none;text-align:center;padding-top:14px;font:700 62px/.95 SG}}.d small{{display:block;font:700 23px IN;letter-spacing:.04em;margin-bottom:5px}}
.ev b{{display:block;font:700 43px/1.08 SG;letter-spacing:-.025em}}.ev p{{font:500 30px/1.3 IN;margin-top:6px;opacity:.8}}
.q{{font:700 40px/1.15 SG;letter-spacing:-.02em;margin-top:20px}}.b{{font:700 43px/1.2 SG;letter-spacing:-.02em}}.m{{font:500 34px/1.42 IN;margin-top:18px}}
.big{{border-radius:22px;padding:56px;text-align:center;font:700 96px/1 SG;letter-spacing:-.03em;margin:44px 0 36px}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin:32px 0 24px}}.c{{border-radius:18px;padding:30px 32px}}.c i{{font:600 28px IN;font-style:normal;display:block}}.c b{{display:block;font:700 76px/1 SG;letter-spacing:-.01em;margin:12px 0 10px;white-space:nowrap}}.c p{{font:500 28px/1.3 IN}}
.ft{{position:absolute;left:60px;right:60px;bottom:32px;display:flex;gap:34px;align-items:center;font:500 20px/1.35 IN}}.ft img{{width:290px;flex:none}}</style>"""
e = lambda s: html.escape(str(s or "")).replace("|", "<br>")
def qr(p, css, px=226):
    """QR for p["qr"] (a full https link): dark on a white tile, same link as the button. Needs: pip install segno"""
    if not p.get("qr"): return ""
    import segno
    return f'<div style="position:absolute;{css};background:#fff;color:#101010;border-radius:22px;padding:18px 18px 14px;text-align:center;font:700 25px SG"><img style="display:block;width:{px}px;height:{px}px;margin-bottom:8px" src="{segno.make(p["qr"], error="m").svg_data_uri(scale=8, border=1, dark="#101010", light="#ffffff")}">Scan to sign up</div>'
def foot(p, logo, col):
    ph = PH.get(p.get("photo") or "")
    cr = f'{"Stock photo" if ph.get("stock") else "Photo"}: {ph["by"]} / Unsplash. ' if ph else ""
    adv = "Not lending advice. " if p["group"] == "homebuyer" else ""
    return f'<div class="ft" style="color:{col}"><img src="{A}logos/cobrand-{logo}.png"><div>{e(p["source"])} {cr}{adv}General info only; details can change. {bold.ID_LINE}. Equal Housing Opportunity.</div></div>'
def page(p):
    k = LOOK[p["group"]]; lay = p["layout"]; q = f'<p class="q" style="color:{{}}">{e(p["question"])}</p>'
    pic = f"url({A}photos/{p['photo']}.jpg)" if p.get("photo") else ""
    if lay in ("events", "sign", "chat", "plan") and not pic: raise SystemExit(f'{p["day"]} {p["group"]}: {lay} needs a photo')
    cells = lambda bg, col, lab: "".join(f'<div class="c" style="background:{bg};color:{col}"><i style="color:{lab}">{e(c["l"])}</i><b>{e(c["v"])}</b><p>{e(c.get("n"))}</p></div>' for c in p["cells"])
    if lay == "events":
        ev = "".join('<div class="ev"><div class="d" style="background:{};color:{}"><small>{}</small>{}</div><div><b>{}</b><p>{}</p></div></div>'.format(k["a"], k["on"], *e(x["d"]).split(" ", 1), e(x["t"]), e(x["p"])) for x in p["events"][:3])
        return f'<div class="ph" style="height:640px;background-image:linear-gradient(#0002,#0000 40%,#0009),{pic}"></div><div class="tag" style="background:{k["chip"]};color:#101010">{e(p["tag"])}</div><h1 style="position:absolute;left:56px;top:290px;color:#fff">{e(p["title"])}</h1><div style="position:absolute;left:0;right:0;top:620px;bottom:0;background:{k["pale"]}"></div><div class="main" style="top:640px;color:{k["ink"]}">{ev}{q.format(k["q"])}</div>' + foot(p, "black", k["ink"])
    if lay == "sign":
        y = k["hi"] if p["group"] != "longbeach" else "#ffc81f"
        fx = "".join(f'<div style="flex:1"><p style="font:600 28px IN;color:{y}">{e(f["l"])}</p><p style="font:700 54px/1.05 SG;letter-spacing:-.03em;margin-top:8px">{e(f["v"])}</p></div>' for f in p["facts"])
        return f'<div class="ph" style="height:1350px;background:#101010"></div><div class="ph" style="height:760px;background-image:{pic}"></div><div class="tag" style="background:#101010;color:{y}">{e(p["tag"])}</div><div class="main" style="top:200px;background:{y};color:#101010;border:9px solid #101010;outline:9px solid {y};border-radius:26px;padding:44px 48px 48px"><p style="font:700 36px SG">{e(p["place"]).upper()}</p><h1 style="font-size:128px;margin-top:12px">{e(p["title"])}</h1></div><div class="main" style="top:800px;color:#fff"><div style="display:flex;gap:40px">{fx}</div><p class="m" style="margin-top:30px">{e(p["more"])}</p>{q.format(y)}</div>' + foot(p, "white", "#c9c6c0")
    btn = lambda b, c: f'<div style="display:inline-block;margin-top:30px;background:{b};color:{c};border-radius:99px;padding:22px 40px;font:700 38px SG;letter-spacing:-.02em">{e(p["button"])}</div>'
    if lay == "chat":
        bub = "".join(f'<div style="display:flex;justify-content:{"flex-end" if i % 2 else "flex-start"};margin-bottom:22px"><div style="max-width:760px;background:{k["a"] if i % 2 else "#fff"};color:{k["dink"] if i % 2 else "#101010"};border-radius:44px;border-bottom-{"right" if i % 2 else "left"}-radius:10px;padding:28px 40px 32px;font:600 46px/1.18 IN;letter-spacing:-.02em;box-shadow:0 14px 40px #0006">{e(t)}</div></div>' for i, t in enumerate(p["bubbles"][:3]))
        return f'<div class="ph" style="height:700px;background-image:linear-gradient(#0003,#0003),{pic}"></div><div class="tag" style="background:{k["chip"]};color:#101010">{e(p["tag"])}</div><div class="main" style="top:176px">{bub}</div><div style="position:absolute;left:0;right:0;top:690px;bottom:0;background:{k["pale"]}"></div><div class="main" style="top:734px;color:{k["ink"]}"><h1 style="font-size:124px;margin-left:-4px">{e(p["title"])}</h1><p class="m" style="margin-top:26px;padding-right:{290 if p.get("qr") else 0}px">{e(p["more"])}</p>{btn("#101010", "#fff")}{qr(p, "right:0;top:0;box-shadow:0 10px 34px #0002")}</div>' + foot(p, "black", k["ink"])
    if lay == "plan":
        ev = "".join('<div style="display:flex;gap:36px;align-items:center;padding:26px 0;border-top:2px solid #ffffff40"><div style="width:196px;flex:none;color:{};font:700 60px/.95 SG;letter-spacing:-.04em">{}<small style="display:block;font:600 32px IN;letter-spacing:0;color:#fff;margin-top:10px">{}</small></div><div><b style="display:block;font:700 46px/1.08 SG;letter-spacing:-.025em">{}</b><p style="font:500 31px/1.3 IN;margin-top:8px;opacity:.9">{}</p></div></div>'.format(k["hi"], *e(x["d"]).split(" ", 1), e(x["t"]), e(x["p"])) for x in p["events"][:2])
        return f'<div class="ph" style="height:1350px;background:{k["dark"]}"></div><div class="ph" style="height:460px;background-image:linear-gradient(#0002,#0000 50%,{k["dark"]}),{pic}"></div><div class="tag" style="background:{k["chip"]};color:#101010">{e(p["tag"])}</div><div class="main" style="top:270px;color:#fff"><h1 style="font-size:142px;margin:0 0 34px -4px">{e(p["title"])}</h1>{ev}<p class="m" style="border-top:2px solid #ffffff40;padding:26px {300 if p.get("qr") else 0}px 0 0;margin-top:0">{e(p["more"])}</p>{btn(k["hi"], "#101010").replace("38px SG", "36px SG").replace("22px 40px", "20px 32px")}{qr(p, "right:0;bottom:-66px", 206)}</div>' + foot(p, "white", "#fff")
    dark = lay in ("update", "numbers"); bg = k["dark"] if dark else k["pale"]; ink = k["dink"] if dark else k["ink"]
    logo = "white" if ink == "#fff" else "black"; size = 140 if lay == "update" else 122
    body = f'<h1 style="font-size:{size}px;margin-left:-4px">{e(p["title"])}</h1>'
    if lay == "update":
        if p.get("big"): body += f'<div class="big" style="background:#0a6f86;color:#fff">{e(p["big"])}</div>'
        body += f'<p class="b" style="margin-top:30px">{e(p["body"])}</p><p class="m">{e(p["more"])}</p>' + q.format("#fff" if ink != "#fff" else k["hi"])
    else:
        body += f'<p class="m">{e(p["sub"])}</p><div class="g">'
        if lay == "numbers": body += cells("#ffffff1c", "#fff", k["hi"] if ink == "#fff" else "#fff") + f'</div><div style="background:{k["hi"]};color:#101010;border-radius:18px;padding:24px 34px;font:700 36px/1.2 SG;letter-spacing:-.02em">{e(p["more"])}</div>' + q.format(ink)
        else:
            c1, c2 = p["cells"]; box = lambda c, b, f: f'<div class="c" style="background:{b};color:{f};min-height:300px"><i>{e(c["l"])}</i><b style="font-size:70px">{e(c["v"])}</b><p style="font:700 38px SG;margin-top:22px">{e(c.get("n"))}</p></div>'
            body += box(c1, "#00000018", k["ink"]) + box(c2, k["a"], k["on"]) + f'</div><p class="m">{e(p["more"])}</p>' + q.format(k["q"])
    return f'<div class="ph" style="height:1350px;background:{bg}"></div><div class="tag" style="background:{"#101010" if ink != "#fff" and dark else (k["hi"] if dark else k["a"])};color:{"#fff" if (ink != "#fff" and dark) or not dark else "#101010"}">{e(p["tag"])}</div><div class="main" style="top:158px;color:{ink}">{body}</div>' + foot(p, logo, ink)
def main(f):
    from playwright.sync_api import sync_playwright
    ps = yaml.safe_load(Path(f).read_text()); out = ROOT / "groups/cards/media"; out.mkdir(parents=True, exist_ok=True)
    docs = ["<!doctype html><meta charset=utf-8>" + CSS + "<body>" + page(p) for p in ps]
    outs = [out / f'{p["day"]}-{p.get("out") or p["group"]}.jpg' for p in ps]; bold.shoot(docs, outs); bad = 0
    with sync_playwright() as w:
        try: b = w.chromium.launch()
        except Exception: b = w.chromium.launch(channel="chrome")
        g = b.new_page(viewport=dict(width=1080, height=1350)); tmp = ROOT / "groups/cards/.t.html"
        for p, d in zip(ps, docs):
            tmp.write_text(d); g.goto(tmp.as_uri()); g.wait_for_timeout(150)
            r = g.evaluate("()=>{const m=[...document.querySelectorAll('.main')],f=document.querySelector('.ft').getBoundingClientRect().top;return [Math.max(...m.map(x=>x.getBoundingClientRect().bottom)),f,Math.max(...[...document.querySelectorAll('h1,.c b,.d')].map(x=>x.scrollWidth-x.clientWidth))]}")
            if r[0] > r[1] - 10 or r[2] > 2: bad += 1; print("TOO LONG:", p["day"], p["group"], [round(x) for x in r])
        tmp.unlink(); b.close()
    print(len(ps), "drawn,", bad, "too long"); sys.exit(bool(bad))
if __name__ == "__main__": main(sys.argv[1])
