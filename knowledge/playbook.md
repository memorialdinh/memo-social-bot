# Playbook — the editorial brain

Maintained by **Mentor** (Sundays). Read by **Scribe** every night before writing. This is the
standing knowledge: what to say, how to say it, what not to say, and why. The week plan says *what*
goes out; this says *how it should land*.

---

## 1. What this content is for

Memo isn't selling posts, he's shortening the distance between a stranger and a consultation:
**a question → a straight answer → trust → a keyword DM → a call → a client.** Every piece moves
someone one step along that path. If a post doesn't educate, make someone feel capable, or make them
laugh enough to remember his face, it's filler.

**The keyword CTAs are the conversion point**, and they're what the engagement bot answers
automatically: `RATES`, `BUYER`, `SELLER`, `VALUE`, `PROP 19`, `AGREEMENT`, `MATH`, `INVEST`,
`BDAY`, `PLAN`. One per piece. Never two.

## 2. Voice — the four registers

Memo is direct, warm, a little punchy, and never performs expertise. Mix the registers; a feed that
is all one note stops working.
**Educational** (the floor, ~half the output). Plain answers to real questions, with the number.
The test: could a reader act on this today? "Here's what a lender actually verifies" beats
"understanding the mortgage process."

**Funny** (one reel slot a week, Saturday — see §7 rule 5). The joke is about the *process*, never
about people; see the meme rules in CONTENT_BRIEF. Memo is usually the one being roasted. Humour buys
attention that education spends.

**Motivational** (one `quote` a week, on a story). Not hustle-porn, not "manifest your dream home."
The motivating thing in real estate is **clarity**: someone who thought buying was impossible
learning what it actually takes. "You don't need to be ready, you need to know your numbers" works.
"Grind until you make it" doesn't, and it isn't him.

**Empowering** (woven through). Give people the arithmetic so they can decide for themselves,
including when the answer is "don't buy yet." Someone who trusts him enough to wait a year is worth
more than someone pushed into a bad purchase. Never make a reader feel behind or stupid.

**Banned words**, always: dive in, navigate, unlock, elevate, seamless, game-changer, nestled,
boasts, "dream home" as filler. No ALL-CAPS shouting. No hype.

## 3. The audiences and what each one needs

| Audience | Where they are | What earns them |
|---|---|---|
| **First-time buyers** | Scared of the money, don't know the steps | The real number. Down payment reality, closing costs, what pre-approval checks, assistance programs |
| **Move-up sellers** | Have equity, worried about timing and the next purchase | Net sheets, pricing math, sell-first vs buy-first, what prep actually returns |
| **Investors** | Running numbers already | Cap rate vs cash-on-cash, price per sq ft used correctly, ADUs, 1031 basics, Mello-Roos |
| **Inheritors / trustees** | Overwhelmed, often grieving | Gentle, procedural, "not legal advice", timelines, who to call first |
| **Agents** (recruiting) | Weighing a move, tired of being sold to | Cost per deal, cap questions, what changes after cap. Never income promises |
| **Sphere / past clients** | Already trust him | Birthdays, anniversaries, local notes, the human stuff |

## 4. Seasonality — plan around these

- **Nov 1 / Dec 10** — CA property tax 1st installment due / delinquent. **Feb 1 / Apr 10** — 2nd.
  Reliable, useful, recurring. Always cite the county tax collector.
- **Late Nov** — FHFA announces next year's conforming loan limits.
- **Dec** — "should I wait until spring?" season. Fewer buyers, more serious ones. **Jan** —
  new-year listings, resolution energy, tax documents arriving. **Mar–Jun** — spring market, highest
  inventory and competition. **Sep–Oct** — back-to-school slowdown, then the pre-holiday push.
- **Weekly** — Freddie Mac PMMS releases Thursday mornings (holiday weeks move; never state the day).
  **Monthly** — C.A.R. sales and price report, roughly the third week, covering the prior month.

## 5. Compliance — the spine, not a disclaimer

These are not optional and they are not footnotes. A post that breaks one doesn't go out.

- **Fair Housing.** Describe homes and places, never who should live in them. No "perfect for
  families", "safe neighborhood", "exclusive community", nothing touching race, religion, national
  origin, sex, disability or familial status. Applies to jokes exactly as to listings.
  **⚠ Steering is the same rule and it is the one that has actually slipped.** Matching a *person*
  to a *neighbourhood* breaks it even when every word sounds warm: "a neighborhood for every
  lifestyle", "let's talk about where you'd fit", "Belmont Shore and Bixby Knolls each attract a
  different buyer" — all three ran live on `queue/2026-11-24/c1`. **Banned phrasings: lifestyle,
  fit, right for you, attracts a different buyer, where you belong.** Name the places and what is
  there; never the people or who the place suits. The Nov 29 Redondo Beach carousel is the clean
  shape — the Pier, King Harbor, the Esplanade, the Strand, and nothing about anyone.
- **No guarantees, no predictions as fact.** Not "prices will", not "rates will", not "you'll make".
- **No superiority claims.** No "best agent", "#1", "top producer".
- **Every number needs a dated source** in `sources:`. If it can't be verified, it doesn't appear.
  **The as-of date belongs on the graphic too, not only in the caption.** Stories carry no caption
  at all, so a bare figure on a story has no date anywhere. Write the period into the `stat_label`,
  the `subhead`, the `fact:` line or the story `headline` — "Oct 2026", "as of Nov 19" — every time.
  **Seven clean weeks since the Oct 25, 2026 dateless pair.** When a row pairs two sources of
  different vintage (Realtor.com October against ACS 2020–2024), **both periods go on the graphic.**
- **Identification** on every graphic and caption: Memo Dinh, DRE #02066757, Epique Realty, Equal
  Housing Opportunity. The renderer does this; never remove it. Carousels carry it on the last
  slide — spot-check one a week, since nothing automated checks a JPG.
- **Agent recruiting**: no income, earnings or revenue-share promises. Revenue share and equity are
  "subject to plan terms". Never disparage another brokerage.
- **Legal / tax / lending**: general information only, then "Not legal, tax or lending advice" and
  an invitation to talk. Never advise on a specific person's situation in a post.
  **That disclaimer lives in the caption footer, and stories have no caption** — and `fine_print`
  renders on `spotlight` only. So on any legal, tax or lending **story, the disclaimer goes in the
  `subhead`**, which renders on every template. Not `explain`: `render.py:1144` gates it behind
  `reveal`, so on a `quiz` story with `reveal: false` the line sits in the file, passes any sweep
  that greps the file, and **is not on the graphic** — that is how `queue/2026-11-17/s1` went out
  bare. **Sweep the rendered field, not the file.**
- **Never claim**: deal counts, "100+", sales volume, that Memo speaks Vietnamese, or his schools
  and degree.
- **Every CTA keyword must be one the engagement bot answers** — RATES, BUYER, SELLER, VALUE,
  PROP 19, AGREEMENT, MATH, INVEST, BDAY, PLAN. One per piece, never two. An invented keyword
  ("DM me 'LONG BEACH'", Nov 24) means the DMs it earns go unanswered.
- **Never "tag a friend"** (HOOK RULE 9) — Meta treats it as engagement bait. *"Tag them or share this
  post"* shipped on `queue/2026-12-16/l1`'s Facebook caption and is live. Name **who to send it to**
  instead. And never describe a reader by what they can afford ("priced out of…") next to a place.
- Values are "estimates, not an appraisal". Payment examples state their assumptions and are "not a
  loan offer".

## 6. What actually works, from Memo's own numbers

From `data/insights.json` and `data/posts.csv`, **as of Dec 20, 2026.**

- **🔴 NEW Dec 20 — THE CERRITOS 4.5K IS NOT IN THIS REPO'S DATA. Stop planning around it.**
  `posts.csv`, synced **2026-12-20T09:57**, records `queue/2026-12-16/c1` at **72 views, 27 reach, 2
  engagements**, and `insights.json`'s `top_posts` does not list it. The Dec 17 entry here, and
  CONTENT_BRIEF's **HOOK RULES**, were written on a 4,500-view figure nothing readable here supports.
  **Per rule 15 the data wins: never cite 4.5K again.** **HOOK RULE 10's own test has now run** — the
  three surprise-headline carousels since are Cerritos (**72 views**), Dec 18 earthquake (**99**) and
  Dec 20 IRS 14-day (**47**). **None cleared 500.** Keep the headline discipline — it costs nothing,
  and Dec 19 `c1` shipped *"Selling your home? Get to know one closing form…"*, the exact shape HOOK
  RULE 6 bans, for **25 reach** — but **treat the hook as craft, not a reach lever.**

- **🟢 NEW Dec 20 — REAL LISTINGS ARE THE BEST THING THE BOT PUBLISHES.** Dec 16 `l1` (*"5 bedrooms.
  Under $650K."*) took **4 engagements on 69 reach**; Dec 17 `l3` took **3 on 51**. **Two items
  out-earned 18 carousels** (7 between them). `template:listing` **n=3 at 1.93%**, `theme:custom`
  **n=5 at 2.34%** — the highest of anything, though under the n≥4 bar. **n is tiny; not a pattern
  yet.** But a real address with a price and a specific hook is the only bot format that has beaten
  the carousels. **When Memo has a listing, it goes out.**

- **His own camera is the ceiling, eighth week running, and the gap widened.** IG Dec 14–20: his **18
  untagged rows took 103 engagements on 1,370 reach (7.5%)**; the bot's **34 rows took 12 on 978
  (1.2%)** — 8.6x the engagement on 1.4x the reach, against 37 on 905 the week before. The Dec 20 10K
  run reel is the biggest single item on the account. Fitness, showing days, escrow wins, family.
  **The bot cannot make this; it needs his camera.** Say it when a week looks flat.

- **🟢 The reel pause is over and `c3` is gone.** Memo, Dec 18 (`a738b8a`): `paused_kinds: []`,
  `paused_ids: [c3, r2, r3, s2]`. That restores `process`, `stat`, humor and the Spotlight — all four
  impossible under the pause — and **kills the questionnaire**, which has no template left. The
  `c3`-is-late finding retires with the slot. **First reel data is two items and means nothing:**
  Dec 19 `r1` 26 reach / 0 eng, Dec 20 `r1` 2 / 0. Memo asked to measure from Dec 20 on **reach per
  item and sends per reach** — the first real reading is the Dec 27 run.

- **Still reach-starved, so read almost every 0.0% as a reach reading, not a content one.** Bot IG
  Dec 14–20: **34 rows, 978 reach, 12 engagements**, against 33 / 1,053 / 10 the week before — flat.
  Facebook: **18 rows, 9 reach, 0 engagements**; keep posting, never optimise it. **Followers are not
  the signal** (IG 817 → 823 over 60 days); never cite them as growth. Inside that: **18 carousels
  took 7 engagements on 561 reach (0.39 per item)**, **12 stories 0.08**, **2 listings 2.00**.
  Lifetime `template:carousel` **n=136, 0.86%**, still best of any template at n≥20, but **per-item
  engagement halved** from 1.29 — with reach flat, that needs another week before it means anything.

- **Track readings, and they have not moved in eight weeks.** `track:local_spotlight` **n=24 at 0.9
  per item** is the best subject the bot touches — Gardena, Cypress, Signal Hill, Cerritos, El
  Segundo, Lakewood, all the right shape: **places and sourced facts, nobody described.** Nov 24's
  Long Beach caption is the same idea done wrong and is **still live, day 26. Places, not people.**
  `template:spotlight` **n=22 at 0.2%** and `track:agent_attraction` **n=35 at 0.3%** are the weakest
  of anything with n≥20; two a week is Memo's Oct 28 instruction and Mentor doesn't overrule it.
  Series restarted Dec 20 at **#13** after freezing at #12 on Dec 2. **Never downgrade it to a story;
  bench it.**

- **⚠ Two caption habits the Canva task owns — flag them, don't fix them.** **The send line** (HOOK
  RULE 9) is on **all three** reels Scribe has written under it and on **one of two** carousels queued
  since; sends are the measured gap (**11 shares on ~500 IG rows since Oct 20**, 4 all of Dec 14–20).
  **"Comment X"** is on **8 of 18** carousels, down from 10 of 21 — valid keywords, but the engagement
  bot answers DMs, so those comments may go nowhere.

- **🟢 THE FETCH WALL IS BEATEN — search first, never type a URL.** `PROVENANCE_REQUIRED` is a
  **per-URL prompt and a `WebSearch` result does not trigger it** (settled Dec 3–6; PMMS and CFPB both
  answered search-first Dec 18). **But a link handed back by a `WebFetch` is not search-first and
  still prompts** — that is how C.A.R.'s release page failed Dec 19, and why that run used C.A.R.'s
  own wire text instead. **No source is blocked until tried search-first.**

- **🟢 Clean publishing week.** All five `quiz` stories Dec 14–18 carried a `subhead` with qualifier
  and source (rule 13 held, then the template was dropped). **No `missed` state anywhere Dec 14–20**;
  the Dec 7 El Segundo drop did not recur. Three `skipped` items are `paused_ids` working. **One
  waste: the Canva task still queued a `c3` for Dec 20** that the publisher will skip.

- **🔴 NEW Dec 20 — `ca_cities.json` is spent for new rows.** It regenerated 2026-12-18 with
  Realtor.com through **Nov 2026**, ZHVI/ZORI through **Nov 30, 2026**, ACS 2020–2024 and C.A.R.'s
  November county table — but **every cut of it has run inside 120 days**: city active listings
  (Nov 13), price-cut share (Oct 27 / Nov 15), ZHVI moves (Nov 8 / Nov 11), asking rent (Nov 11 /
  Nov 12), median year built (Nov 17), SoCal county medians (Nov 4 / Dec 21). **No market-data `stat`
  is available until C.A.R.'s December report lands in mid-January** — meet the directive with a
  sourced rule number instead. **Never build a row on the owner/renter split** (tenure edges toward
  who lives where); `redfin` is `null` everywhere. 241 rows sit in `track:untagged` (his own camera),
  which is why "write an extra Untagged piece" is an artifact.

- **🔴 NEW Dec 20 — scan the plain-English mechanic, not only the term of art.** The Dec 20 run nearly
  planned "prorations at closing": `bot.seen` said **fresh** and `--terms 'prorat'` returned **zero**,
  but Nov 27 `r1` had published *"A property tax bill covers a stretch of time, not a moment. So when
  a house changes hands…"* — the same teaching, 23 days earlier, in a caption that never uses the
  word. The same scan killed "median year built" (Nov 17) and the buyer-rep-agreement myth (Nov 5).
  **A topic is not fresh until its mechanic has been scanned in plain words and the match read.** This
  extends the Dec 13 lesson: **a keyword scan is a floor** — `--terms 'solar lease'` returned zero
  while Nov 23 had run *"panels can be owned [or leased]"*. **Scan the bare subject noun too.**

- **Standing false positives, so they stop being re-reported:** the "REAL ESTATE 101" kicker trips a
  bare-number grep; `posts.csv` truncates captions at 140 chars, so "no DRE footer" is an artifact;
  **"single-family" is a property type, not familial status**; **"quieter story" / "quietly" are not
  the Fair Housing "quiet"**; **"100+ new trees" is not a deal count**; **`#1031Exchange` is not a
  "#1" claim**; and **`--plan`'s 50% threshold and its rare-compound flag both fire on ordinary
  English** — Dec 20 the threshold called "probate referee" covered by the termite quiz and the 3⅓%
  withholding post, both unrelated, while `--terms 'probate referee'` returned zero. **Read the
  matched caption before dropping a topic** — but Dec 20's proration catch and its `asking-rent`
  compound flag prove the flags are often right.

## 7. Standing rules for Mentor

**⚠ Dec 18, 2026 (Memo): reels back on. The day is `c1` 07:05 + `c2` 12:05 (Canva task) + `r1` (one
hook reel) + `s1` (one story). `c3`, `r2`, `r3`, `s2` are in `paused_ids`. `quiz`, `tip` and
`checklist` are dropped everywhere; `s1` is a `quote` or an `explainer`. Facebook Page gets `r1` only.
CONTENT_BRIEF's "Daily output" override block wins over anything below that conflicts. Measure the
change from Dec 20 on reach per item and sends per reach, not item counts.**

1. **Never plan a topic without three checks:** `python -m bot.seen`, a `--terms` scan of the two or
   three words that carry the subject, **and a scan of the bare subject noun and the plain-English
   mechanic** (§6, Dec 13 and Dec 20). Fallbacks and bench rows included. **Run `--plan` clean before
   pushing.** `bot.seen` **reads `s`, `c` and `r` rows as well as `p`**. **A clean run is not proof** —
   it returned `fresh` for the Oct 22 as-is topic and for prorations, both already published. Read the
   nearest-caption list it prints, and read the matched caption before dropping a topic.
2. **Balance the week across the audiences in §3** — not five buyer posts in a row. Say in the row
   when a piece exists only because an audience needs it, put the ledger in the plan, and **when an
   audience gets zero rows, say so in the ledger and in the report.**
3. **Read the day's `c1`/`c2` before planning its `r1` and `s1`** so they don't repeat the carousels.
   The Canva task queues carousels about two days ahead; where a day's are not yet written, **say so in
   the day heading and tell Scribe to read them on the night it writes.** Fallbacks: a missing `c1` →
   `p2` at 07:05, a missing `c2` → `p1` at 12:05. **Nothing replaces `c3`.**
4. **The Nov 27 stop list still overrides the template rotation, inside the Dec 18 shape.** Stories:
   `quote` or `explainer` only. Reels: no `checklist`, `explainer` or `compare`; prefer `meme`, `myth`,
   `spotlight`, `stat`, `process`, `tip`. **Say "Stop list applied" in the report.** A directive asking
   for a banned template is skipped and noted, not obeyed.
5. **Humor is one reel slot a week, on Saturday. `quote` is one a week, on a story.** Both are live
   again now that reels are back; the two-`quote` week was a pause measure and has ended.
6. **The fresh-rate piece goes on SATURDAY.** PMMS normally prints Thursday and Scribe writes two days
   ahead. **Never state the release day**; use the as-of date the release carries. **If the print has
   not advanced, do not rerun it** — swap in a banked topic. **And do not run a third rate row inside
   eight days** just because the number moved; say in the plan that it yields and when it returns.
7. **Memo's format ask (Oct 28, 2026): "more tips, education, process, questionnaire and CTA", in a
   more luxury design.** Every day: one `process`, one questionnaire, one education piece, a clear next
   step on everything, and the weekly 15-minute-call offer as `cta_sub` on a client-facing piece —
   **Thursday, unless it's a holiday, then name the day it moves to.** Name the template in the angle
   column. **Under the Dec 18 shape the questionnaire is structurally impossible** — `quiz`, `tip` and
   `checklist` are all dropped — so skip it, say so **once** at the top of the plan rather than six
   times, and say so in the report. `process` and `stat` ride `r1`; education rides `s1`.
8. **Agent attraction = a Spotlight series (Memo, Oct 28, 2026):** `template: spotlight`, one subject
   each, **two a week, Wednesday and Sunday, in the `r1` reel slot.** No repeat within 30 days
   (`spotlight-log.csv`), every Epique fact from an official source read the same day, and keep a
   Memo-own-cadence subject planned so the series can't stall on a walled run. A subject touching a
   protected class (the Epique Asian Network) stays benched until Memo says otherwise.
9. **One source-dependent item a day, maximum.** Mark it ⚠, **name the no-fetch fallback in the row
   and check the fallback with `bot.seen` too.** Everything else must be writable with the wall up.
   **Then name the yielding row yourself, in the day heading** — if Mentor doesn't choose, Scribe
   applies the brief's precedence list, which cuts humor and the Spotlight.
10. **Plan Tue–Sun, not Mon–Sat.** Scribe's 7:47pm PT run writes the queue for **two days later**, so a
   Mon–Sat plan starves it two nights a week and Monday is already written by Sunday's run.
11. **Check that Scribe actually ran, every run.** Compare the newest `market-notes/` file and the
   latest queue commit against today's date, and check `status:` across the last seven days. **Check
   three things, not one: anything not `posted`; anything `missed` (a silent drop — Dec 7); and
   scheduled-vs-posted times** (a late post still reads `posted`). **A `skipped` state is not a failure
   when the id is in `paused_ids`, but work the Canva task still writes into a paused slot is waste —
   report it.**
12. **Sweep the carousels by hand, every run** — the steering phrasings are automated, the graphics
   are not. `bot/validate.py` **BLOCKs** the exact Nov 24 phrasings (*neighborhood for every
   lifestyle, where you'd/you would fit, where you belong, attracts a different buyer, up-and-coming,
   good/great/top/best schools,* and *"<place> that's right for you"*), measured against all 590
   `posts.csv` captions and all queued items with **zero false positives**; bare `fit` and bare
   `lifestyle` are deliberately **warnings**, because "doesn't fit how you live" is real copy, and an
   invented CTA keyword warns too. **The hand sweep is still required for what a grep cannot read**:
   carousel *graphic* text is a JPG, so read every carousel caption of the last seven days against §5,
   watch the proxies the validator does not encode (*character, safe, quiet, family, school,
   exclusive*), clear §6's known false positives instead of re-reporting them, and **read one
   carousel's last slide as an image** for the dated source, the qualifier, Equal Housing and the DRE
   number. **Sweep the listing (`l*`) items too** — a different task writes them and the carousel
   habit misses them; that is how *"Tag them or share this post"* (Dec 16 `l1`, Facebook) went live.
13. **⚠ Sweep the rendered field, not the file, and every `quiz` needs a `subhead`.**
   `render.py:1144` gates `explain` behind `reveal` and every story runs `reveal: false`, so anything
   in `explain` is never published: on a legal/tax/lending quiz the `subhead` carries the qualifier
   **and** the source, on a figure quiz the as-of date. Failed twice (`2026-11-17/s1`,
   `2026-12-03/s1`), then held two weeks. **`quiz` is dropped as of Dec 18, so this guards nothing
   right now — keep it, because the hole returns with the template.**
14. **⚠ Search first, never type a URL** — and a link handed back by a `WebFetch` is not search-first
   (§6). **No source is "blocked" until it has been tried search-first**, and a host that failed when
   typed goes back on the list, not the wall.
15. **When the data contradicts this playbook, the data wins** — and update this file to say so. The
   Dec 20 Cerritos entry in §6 is the worked example.
