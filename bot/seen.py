"""Has Memo posted this before?

Checks a topic against his REAL posting history — the captions analytics pulled
from Instagram and Facebook (data/posts.csv), going back further than this bot
has existed — not just the bot's own topic log.

  python -m bot.seen "price per square foot"
  python -m bot.seen "rate lock" "title insurance" "HOA dues"
  python -m bot.seen --days 180 "ADU"
  python -m bot.seen --plan                      # every p/r/s/c topic in week-plan.md
  python -m bot.seen --terms "as-is" "disclos"   # literal keyword scan

Exit code is 1 if anything matched, so a workflow can fail on a duplicate.

READ THIS BEFORE TRUSTING A "fresh" (Dec 7, 2026)
-------------------------------------------------
This tool is necessary but NOT sufficient, and on Dec 7 2026 it said `fresh` for
"selling a California home as-is does not remove the seller's duty to disclose",
a topic Memo had published on Oct 22 ("'As-is' doesn't mean buy it blind", IG and
Facebook) and again on Sep 23. Three separate causes, all now fixed or surfaced:

  1. `as-is` was INVISIBLE. The old tokenizer split on hyphens, so "as-is" became
     "as" + "is" and both were dropped as stopwords. Hyphenated compounds are now
     kept whole, and a caption containing one is reported outright (`compound`).
  2. `disclose` did not match `disclosure`. There is now light stemming.
  3. A long topic sentence DILUTES the score. The score is the share of the
     topic's distinctive words found in a caption, so a 20-word topic needs 10 of
     them to cross 50%. The brief tells writers to feed a full sentence, which
     fought the maths.

Cause 3 cannot be fixed by lowering the threshold, and that was measured, not
assumed: across the 120-day corpus the top-scoring caption for that burned topic
matched on *generic* words (california / know / sell) rather than the real repeat,
so every threshold that catches true repeats also floods false positives. The
threshold therefore stays at 0.5 for the hard ALREADY COVERED verdict, and
instead of a bare "fresh" this tool now ALWAYS prints the nearest captions it
found, with the words they share, so a near miss is visible and a human judges it.

**So: a clean run here is not proof. Also keyword-scan the caption column**
(`--terms`, or a grep of data/posts.csv) with the two or three words that carry
the topic's subject. That is the check that caught the Oct 22 repeat.
"""
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path
import sys
from datetime import timedelta

from .common import DATA, ROOT, now

# words too common to mean anything on their own
STOP = {"the", "a", "an", "and", "or", "of", "to", "in", "on", "for", "your", "you", "it",
        "is", "are", "what", "how", "why", "with", "that", "this", "at", "be", "not", "do",
        "does", "can", "when", "from", "by", "as", "if", "my", "me", "but", "so", "about",
        "home", "homes", "house", "real", "estate", "buyer", "buyers", "seller", "sellers"}

NEAR_SHOWN = 3          # nearest captions printed when nothing crosses the threshold

# A hyphenated term only forces an ALREADY COVERED verdict if it is RARE in the
# history. Measured over the 475-caption corpus on Dec 7 2026: "as-is" appears in
# 3 captions (a real subject), while "down-payment" (6), "as-of" (7) and
# "30-year" (15) are everyday vocabulary. Without this floor, --plan flagged the
# duplex-loan row on "down-payment" and the PMMS row on "30-year"/"as-of" —
# words that came from the plan's guardrail prose, not from either subject.
# Common compounds still count toward the overlap score and the nearest list.
COMPOUND_RARE_MAX = 4


def stem(w: str) -> str:
    """Crude, deliberately conservative: disclosure/disclose -> disclos."""
    for suf in ("ations", "ation", "ions", "ion", "ures", "ure", "ings", "ing", "ed", "es", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            w = w[: -len(suf)]
            break
    if w.endswith("e") and len(w) >= 6:
        w = w[:-1]
    return w


def words(s: str) -> set:
    """Distinctive, stemmed words. Hyphenated compounds are kept whole."""
    s = (s or "").lower().replace("’", "'")
    out = set()
    for w in re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)+|[a-z0-9]+", s):
        if "-" in w:
            out.add(w)              # as-is, pre-approved, rent-vs-own, step-up
            continue
        if w in STOP or len(w) <= 2:
            continue
        out.add(stem(w))
    return out


def compounds(s: str) -> set:
    """Hyphenated terms — the most distinctive thing a topic usually carries."""
    s = (s or "").lower().replace("’", "'")
    return set(re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)+", s))


def history(days: int) -> list[dict]:
    path = DATA / "posts.csv"
    if not path.exists():
        print(f"! {path} is missing — run `python -m bot.analytics` first. "
              "Without it a topic cannot be checked and should NOT be assumed fresh.", file=sys.stderr)
        sys.exit(2)
    since = (now() - timedelta(days=days)).isoformat()
    out = []
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if (r.get("caption") or "").strip() and (r.get("posted_at") or "") >= since:
                out.append(r)
    return out


def _row(score, why, r, shared) -> tuple:
    return (round(score, 2), why, r["posted_at"][:10], r["platform"],
            ",".join(sorted(shared)[:4]), r["caption"][:100].replace("\n", " "))


def _dedupe(hits: list[tuple]) -> list[tuple]:
    """One row per distinct caption; the same post appears on both platforms."""
    seen, uniq = set(), []
    for h in sorted(hits, reverse=True):
        k = h[5][:50]
        if k in seen:
            continue
        seen.add(k)
        uniq.append(h)
    return uniq


def compound_df(rows: list[dict], terms) -> dict:
    """How many captions each term appears in, hyphenated OR spaced.

    It must count exactly the way the matcher below matches, or the rarity floor
    is meaningless: captions write "down payment" and "as of" unhyphenated, so
    counting only the hyphenated form scored them as rare and they forced false
    ALREADY COVERED verdicts on the duplex-loan and PMMS plan rows.
    """
    lows = [(r.get("caption") or "").lower().replace("’", "'") for r in rows]
    df = {}
    for t in set(terms):
        spaced = t.replace("-", " ")
        df[t] = sum(1 for c in lows if t in c or spaced in c)
    return df


def word_df(rows: list[dict]) -> dict:
    """How many captions each distinctive stem appears in."""
    df = {}
    for r in rows:
        for w in words(r.get("caption") or ""):
            df[w] = df.get(w, 0) + 1
    return df


def _relevance(shared: set, tw: set, wdf: dict, n: int) -> float:
    """Rarity-weighted share: sharing 'zestimat' counts for far more than 'number'.

    The nearest list is only useful if the real repeat is IN it. Ranked by plain
    word share, the Oct 23 "Your Zestimate isn't your sale price" post placed
    below three captions that merely shared the word "number", so the one post a
    human needed to see was off the list.
    """
    import math
    if not tw:
        return 0.0
    idf = lambda w: math.log(n / (1 + wdf.get(w, 0))) + 1.0
    total = sum(idf(w) for w in tw)
    return (sum(idf(w) for w in shared) / total) if total else 0.0


def check(topic: str, rows: list[dict], threshold: float, cdf: dict | None = None,
          wdf: dict | None = None) -> tuple[list[tuple], list[tuple]]:
    """Returns (hard hits, nearest misses). A hard hit means ALREADY COVERED."""
    tw = words(topic)
    if not tw:
        return [], []
    tc_all = compounds(topic)
    if cdf is None:
        cdf = compound_df(rows, tc_all)
    if wdf is None:
        wdf = word_df(rows)
    # only rare compounds carry a hard verdict — see COMPOUND_RARE_MAX
    tc = {c for c in tc_all if cdf.get(c, 0) <= COMPOUND_RARE_MAX}
    hard, near = [], []
    for r in rows:
        cap = r["caption"]
        low = cap.lower().replace("’", "'")
        cw = words(cap)
        if not cw:
            continue
        shared = tw & cw
        overlap = len(shared) / len(tw)
        # A distinctive compound appearing outright is the strongest signal there
        # is: "as-is" in a caption means that caption is about as-is. The spaced
        # form is checked too, because Sep 23 wrote it "AS IS".
        hit_c = {c for c in tc if c in low or c.replace("-", " ") in low}
        if topic.lower().strip() in low:
            hard.append(_row(1.0, "phrase", r, shared))
        elif hit_c:
            hard.append(_row(max(overlap, 0.99), "compound " + ",".join(sorted(hit_c)), r, shared))
        elif overlap >= threshold:
            hard.append(_row(overlap, f"overlap {overlap:.0%}", r, shared))
        elif shared:
            rel = _relevance(shared, tw, wdf, len(rows) or 1)
            near.append(_row(rel, f"overlap {overlap:.0%}", r, shared))
    return _dedupe(hard)[:4], _dedupe(near)[:NEAR_SHOWN]


def term_hits(pattern: str, rows: list[dict]) -> list[tuple]:
    """Literal keyword scan of the caption column — the check that caught Oct 22."""
    try:
        rx = re.compile(pattern, re.I)
    except re.error as e:
        print(f"! bad pattern {pattern!r}: {e}", file=sys.stderr)
        sys.exit(2)
    return _dedupe([_row(1.0, "term", r, set()) for r in rows if rx.search(r["caption"] or "")])[:6]


def _week_plan():
    """The week plan moved to the PRIVATE repo memo-social-brain (writer/week-plan.md) on Dec 29, 2026.
    Look for a clone of it next to this repo (or at $MEMO_BRAIN); the public file is only a "MOVED" note."""
    import os
    for base in filter(None, [os.environ.get("MEMO_BRAIN"), ROOT.parent / "memo-social-brain", Path.home() / "memo-social-brain"]):
        p = Path(base) / "writer" / "week-plan.md"
        if p.exists():
            return p
    p = ROOT / "knowledge" / "week-plan.md"
    if p.exists() and not p.read_text(encoding="utf-8").startswith("MOVED"):
        return p
    print("! week plan not found: clone memorialdinh/memo-social-brain next to this repo (writer/week-plan.md)", file=sys.stderr)
    return None


def plan_topics() -> list[str]:
    p = _week_plan()
    if not p:
        return []
    out = []
    for line in p.read_text(encoding="utf-8").splitlines():
        # p/r AND s/c rows — stories used to be skipped here, which is why the
        # brief told Mentor to hand-run every story topic separately.
        if re.match(r"\|\s*[prsc]\d\s*\|", line):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) >= 4:
                out.append(cells[3])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("topics", nargs="*")
    ap.add_argument("--days", type=int, default=120)
    ap.add_argument("--threshold", type=float, default=0.5,
                    help="share of the topic's distinctive words that must appear (0-1)")
    ap.add_argument("--plan", action="store_true", help="check every topic in knowledge/week-plan.md")
    ap.add_argument("--terms", action="store_true",
                    help="treat the arguments as literal keyword patterns and scan captions")
    a = ap.parse_args()

    topics = list(a.topics) + (plan_topics() if a.plan else [])
    if not topics:
        ap.error("give a topic, or --plan")

    rows = history(a.days)
    what = "pattern(s)" if a.terms else "topic(s)"
    print(f"checking {len(topics)} {what} against {len(rows)} posts from the last {a.days} days\n")
    bad = 0

    if a.terms:
        for t in topics:
            hits = term_hits(t, rows)
            if hits:
                bad += 1
                print(f"✗ FOUND — /{t}/")
                for _, _, d, plat, _, cap in hits:
                    print(f"    {d}  {plat:<9} {cap}")
            else:
                print(f"✓ no caption matches /{t}/")
            print()
        print(f"{bad} of {len(topics)} pattern(s) found in history")
        sys.exit(1 if bad else 0)

    cdf = compound_df(rows, {c for t in topics for c in compounds(t)})
    wdf = word_df(rows)
    for t in topics:
        hard, near = check(t, rows, a.threshold, cdf, wdf)
        if hard:
            bad += 1
            print(f"✗ ALREADY COVERED — {t}")
            for score, why, d, plat, shared, cap in hard:
                print(f"    {d}  {plat:<9} [{why}]  {cap}")
        else:
            print(f"✓ nothing over {a.threshold:.0%} — {t}")
            if near:
                print(f"    nearest in history — JUDGE THESE YOURSELF, the score is not proof:")
                for score, why, d, plat, shared, cap in near:
                    print(f"      {score:.0%} close  {d}  {plat:<9} shares: {shared or '-'}")
                    print(f"            {cap}")
            print("    ! also keyword-scan it:  python -m bot.seen --terms '<two or three subject words>'")
        print()
    print(f"{bad} of {len(topics)} already covered")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
