"""Checks every queued item before it can post: format, caption limits,
compliance language and risky wording (Fair Housing, guarantees).

  python -m bot.validate          # check the next few days, exit 1 on errors
"""
from __future__ import annotations

import re
import sys

from .common import CFG, KINDS, ROOT, load_items, recent_days

LIMITS = {"instagram": 2200, "facebook": 60000, "linkedin": 3000, "tiktok": 2200}
HASHTAG_LIMIT = {"instagram": 5}  # IG cap since Dec 2025; publisher trims extras

# Wording that creates legal/compliance risk in real estate advertising.
BLOCK = [
    r"\bguarantee(d|s)?\b", r"\brisk[- ]free\b", r"\b100\+ deals\b",
    r"\bno section 8\b", r"\bsection 8 not\b",
    r"\b(perfect|ideal|great) for (families|kids|couples|singles|retirees)\b", r"\bfamily[- ]friendly neighborhood\b",
    r"\bsafe neighborhood\b", r"\bexclusive (community|neighborhood)\b", r"\bbachelor pad\b",
    r"\b(christian|church|jewish|muslim|hispanic|asian|white|black) (neighborhood|community|area)\b",
    r"\bno (kids|children|pets allowed for families)\b", r"\bable[- ]bodied\b",
    # Steering — playbook section 5. Matching a PERSON to a PLACE breaks Fair
    # Housing even when every word sounds warm. All of these ran live on
    # queue/2026-11-24/c1 and nothing automated caught them, because the hand
    # sweep was the only thing reading carousel captions. Measured against all
    # 590 captions in data/posts.csv: these patterns hit that post and nothing
    # else. Bare "fit" and bare "lifestyle" are NOT here on purpose — "doesn't
    # fit how you live" (Nov 5) and "fits your lifestyle" (Jun 30) are real
    # copy, so they warn below instead of blocking.
    r"\bneighborhood[s]?\s+(for|with)\s+every\s+lifestyle\b",
    r"\bwhere\s+you(?:['’]d|\s+would)?\s+fit\b",
    r"\bwhere\s+you\s+belong\b",
    r"\battract[s]?\s+(?:a\s+)?different\s+(?:buyer|kind|crowd)",
    r"\bup[- ]and[- ]coming\b",
    r"\b(?:good|great|top|best)\s+schools?\b",
    r"\b(?:neighborhood|community|area|city|town|zip)\w*\s+(?:that(?:'s|’s)?\s+|is\s+)?right\s+for\s+you\b",
]
WARN = [
    r"\bbest agent\b", r"\b#1\b", r"\bnumber one\b", r"\bwill (go up|appreciate|increase) in value\b",
    r"\bcan't lose\b", r"\bprices will\b", r"\brates will\b",
    # Fair Housing adjacents: legitimate in some copy, steering in others, so the
    # writer decides. "lifestyle" is only steering when it describes who a PLACE
    # suits; the same word about a home's layout is fine.
    r"\blifestyle\b", r"\bright\s+for\s+you\b", r"\bfind\s+yours\b",
]

# Keyword CTAs the engagement bot actually answers (playbook section 5). An
# invented one means the DMs it earns go unanswered — queue/2026-11-24/c1 said
# "DM me LONG BEACH", which nothing replies to.
CTA_KEYWORDS = {"RATES", "BUYER", "SELLER", "VALUE", "PROP 19", "AGREEMENT",
                "MATH", "INVEST", "BDAY", "PLAN"}


TEMPLATES = ("tip", "process", "checklist", "quiz", "explainer", "compare", "cta", "spotlight",
             "stat", "myth", "meme", "quote")


def _n(v) -> int:
    return len(v) if isinstance(v, (list, tuple)) else 0


def template_errors(d: dict) -> list[str]:
    """Each template needs its own fields, or the graphic renders half-empty."""
    t = (d.get("template") or "").strip().lower()
    errs = []
    if t and t not in TEMPLATES:
        errs.append(f"unknown design.template '{t}' (use one of: {', '.join(TEMPLATES)})")
    if t == "tip" and _n(d.get("points")) < 2:
        errs.append("tip template needs 2-5 design.points")
    if t == "process" and _n(d.get("steps") or d.get("points")) < 3:
        errs.append("process template needs 3-5 design.steps")
    if t == "checklist" and _n(d.get("questions") or d.get("points")) < 3:
        errs.append("checklist template needs 3-6 design.questions")
    if t == "quiz":
        n = _n(d.get("options"))
        if not 2 <= n <= 4:
            errs.append("quiz template needs 2-4 design.options")
        if not (d.get("question") or d.get("headline")):
            errs.append("quiz template needs design.question or design.headline")
    if t == "explainer" and not (d.get("term") and d.get("definition")):
        errs.append("explainer template needs design.term and design.definition")
    if t == "compare":
        for side in ("left", "right"):
            v = d.get(side)
            pts = v.get("points") if isinstance(v, dict) else v
            if _n(pts) < 2:
                errs.append(f"compare template needs design.{side} with a label and 2-5 points")
    if t == "spotlight":
        if _n(d.get("points")) < 2:
            errs.append("spotlight template needs 2-4 design.points (what it means for the agent)")
        if d.get("photo"):
            from .common import ROOT
            if not (ROOT / str(d["photo"])).exists():
                errs.append(f"spotlight photo not found: {d['photo']} (upload it to assets/spotlights/)")
            if not d.get("consent"):
                errs.append("a spotlight featuring a person needs design.consent: the date they OK'd it in writing")
    if t == "cta" and not d.get("cta"):
        errs.append("cta template needs design.cta (the one next step)")
    return errs


def length_warnings(d: dict) -> list[str]:
    """Long text shrinks on the graphic. Warn so the writer tightens it."""
    w = []
    words = lambda s: len(str(s).replace("*", "").split())
    if d.get("headline") and words(d["headline"]) > 10:
        w.append(f"headline is {words(d['headline'])} words — keep it to 9 or fewer")
    for key, cap in (("points", 14), ("questions", 12), ("options", 8)):
        for p in d.get(key) or []:
            if not isinstance(p, dict) and words(p) > cap:
                w.append(f"{key} item over {cap} words: '{str(p)[:40]}…'")
    for s in d.get("steps") or []:
        txt = " ".join(str(v) for v in s.values()) if isinstance(s, dict) else str(s)
        if words(txt) > 16:
            w.append(f"step over 16 words: '{txt[:40]}…'")
    if d.get("cta") and words(d["cta"]) > 8:
        w.append("cta over 8 words")
    return w


# Acronyms and label words that legitimately appear in caps next to a CTA and
# are not meant to be engagement keywords.
SAFE_CAPS = {
    "DM", "DRE", "IRS", "CFPB", "FHA", "VA", "HUD", "HOA", "ADU", "JADU", "PMMS",
    "CPA", "EPA", "BOE", "FTB", "FHFA", "MLS", "PMI", "STR", "TDS", "NHD", "ZIP",
    "CFR", "ULA", "CMC", "ESMC", "GMC", "LBMC", "SB", "AB", "PT", "PST", "USD",
    "CAR", "ICA", "LLC", "AND", "THE", "FOR", "YOU", "OK",
}


def cta_keyword_warnings(d: dict) -> list[str]:
    """A keyword CTA only pays off if the engagement bot answers that word.

    queue/2026-11-24/c1 said "DM me LONG BEACH"; nothing replies to that, so
    every DM it earned went unanswered. Only text around a DM/Comment/Reply verb
    is examined, so quiz options ("Comment A, B or C") and prose are left alone.
    """
    out, seen = [], set()
    texts = [str((d.get("design") or {}).get("cta") or "")]
    texts += [str(v) for v in (d.get("captions") or {}).values()]
    for t in texts:
        for sentence in re.split(r"[.!?\n]", t):
            if not re.search(r"\b(DM|Comment|Reply|Text|Message)\b", sentence, re.I):
                continue
            stripped = sentence
            for kw in sorted(CTA_KEYWORDS, key=len, reverse=True):
                stripped = re.sub(re.escape(kw), " ", stripped)
            for tok in re.findall(r"\b[A-Z][A-Z0-9]{2,}\b", stripped):
                if tok in SAFE_CAPS or tok in seen:
                    continue
                seen.add(tok)
                out.append(f"CTA keyword '{tok}' is not one the engagement bot answers "
                           f"(use one of: {', '.join(sorted(CTA_KEYWORDS))})")
    return out


def check(item) -> tuple[list[str], list[str]]:
    errs, warns = [], []
    d = item.d
    if item.kind not in KINDS:
        errs.append(f"kind must be one of {KINDS}")
    if item.track not in CFG["tracks"]:
        errs.append(f"unknown track '{item.track}' (see config.yaml → tracks)")
    design = d.get("design") or {}
    if not (design.get("headline") or d.get("topic")):
        errs.append("design.headline is required")
    if design.get("template") == "meme" and not (design.get("setup") and design.get("punch")):
        errs.append("meme template needs both design.setup and design.punch")
    if design.get("template") == "quote" and not design.get("quote"):
        errs.append("quote template needs design.quote")
    errs += template_errors(design)
    warns += length_warnings(design)
    warns += cta_keyword_warnings(d)
    if item.kind != "story":
        for p in item.platforms():
            cap = item.caption(p)
            if not cap:
                errs.append(f"missing caption for {p}")
                continue
            if len(cap) > LIMITS[p]:
                errs.append(f"{p} caption too long ({len(cap)}/{LIMITS[p]})")
            if p in HASHTAG_LIMIT and len(re.findall(r"#(?=\w*[A-Za-z])\w+", cap)) > HASHTAG_LIMIT[p]:
                # Not an error: common.cap_hashtags trims to the first 5 at publish time.
                warns.append(f"{p}: more than {HASHTAG_LIMIT[p]} hashtags, extras will be trimmed")
    text = " ".join([str(design), str(d.get("captions", ""))]).lower()
    for pat in BLOCK:
        if re.search(pat, text):
            errs.append(f"compliance: blocked wording matches '{pat}'")
    for pat in WARN:
        if re.search(pat, text):
            warns.append(f"check wording: '{pat}'")
    if item.track == "laws_and_updates" and not d.get("sources"):
        errs.append("law posts must list at least one source (official .gov preferred)")
    return errs, warns


def _key(it) -> str:
    d = it.d.get("design") or {}
    txt = (d.get("headline") or it.d.get("topic") or "").lower()
    return " ".join(re.findall(r"[a-z0-9]+", txt))


def duplicates() -> dict:
    """Same headline/topic already used in the last 120 days (or twice in the queue) = duplicate."""
    from datetime import timedelta
    from .common import now
    since = now().date() - timedelta(days=120)
    seen, dups = {}, {}
    for it in sorted(load_items(), key=lambda i: (i.day, i.id)):
        if it.day < since or it.kind == "story":
            continue
        k = _key(it)
        if not k:
            continue
        if k in seen:
            dups[(it.day, it.id)] = seen[k]
        else:
            seen[k] = f"{it.day}/{it.id}"
    return dups


PRIVATE = ["CONTENT_BRIEF.md", "knowledge/playbook.md", "knowledge/week-plan.md", "knowledge/timing-notes.md", "knowledge/buyer-math.md"]


def private_leaks() -> list[str]:
    """Memo, Dec 29 2026: nobody (or any AI) may copy his strategy. These files live in the PRIVATE repo
    memorialdinh/memo-social-brain (writer/); here they must stay short "MOVED" notes."""
    out = []
    for rel in PRIVATE:
        f = ROOT / rel
        if f.exists() and not f.read_text(encoding="utf-8", errors="replace").startswith("MOVED"):
            out.append(f"{rel} holds real content in this PUBLIC repo: move it to memo-social-brain writer/ and restore the MOVED note")
    notes = ROOT / "knowledge" / "market-notes"
    if notes.exists():
        extra = [x.name for x in notes.iterdir() if x.name != "README.md"]
        if extra:
            out.append(f"knowledge/market-notes/ has {len(extra)} note(s) in this PUBLIC repo: move them to memo-social-brain writer/market-notes/")
    return out


def main():
    bad = 0
    for e in private_leaks():
        print(f"✗ PRIVATE: {e}")
        bad += 1
    dups = duplicates()
    for it in load_items(recent_days(0, 7)):
        errs, warns = check(it)
        if (it.day, it.id) in dups and not any((it.d.get("status") or {}).get(p, {}).get("state") == "posted" for p in it.platforms()):
            errs.append(f"duplicate of {dups[(it.day, it.id)]} — write a new angle")
        tag = f"{it.day}/{it.id}"
        for w in warns:
            print(f"⚠ {tag}: {w}")
        for e in errs:
            print(f"✗ {tag}: {e}")
        if errs:
            bad += 1
            # an item with errors never auto-posts
            if not it.d.get("approved_override") and it.d.get("approved") is not False:
                it.d["approved"] = False
                it.d["blocked_reason"] = "; ".join(errs)[:500]
                it.save()
    print(f"validate: {bad} item(s) with errors")
    sys.exit(1 if bad and "--strict" in sys.argv else 0)


if __name__ == "__main__":
    main()
