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

From `data/insights.json` and `data/posts.csv`, **as of Dec 27, 2026.** Condensed every week; a finding
is kept only while it still changes a decision.

**What earns.**
- **🟢 The best thing on this account is Memo narrating a real address.** Dec 22's Winchester listing
  reel ($644,500): **511 views, 347 reach, 35 engagements, 14 shares** — `insights.json`'s #2 post, and
  **more sends from one post than the account had recorded since Oct 20.** The bot's carousel of the
  *same house* (Dec 16 `l1`) took 4 engagements on 69 reach: **5x the reach, 9x the engagement, same
  listing, same week.** Sends are the ranking signal and the account's measured gap. **When Memo has a
  listing it goes out, as a reel he narrates.** `template:listing` n=3 at 1.96% and `theme:custom` n=5
  at 2.43% are the highest readings of anything and still under the n≥4 bar — **direction, not proof.**
- **His own camera is the ceiling, ninth week running.** IG Dec 21–27: his **16 untagged rows, 80
  engagements on 1,471 reach (5.44%), 16 shares**; the bot's **26 rows, 11 on 1,049 (1.05%), 0 shares.**
  The gap narrowed from 8.6x to 5.2x only because his week was quieter. Fitness, showing days, escrow
  wins, family. **The bot cannot make this. Say it when a week looks flat.**
- **🔴 The reel slot is the WEAKEST bot format on the measure Memo asked for.** He asked on Dec 20 to
  judge the Dec 18 change on **reach per item and sends per reach.** Dec 21–27, bot rows, Instagram:
  **carousels 49.4 reach/item, reels 34.7, stories 28.4. Sends per reach 0.00% on all three — zero
  shares across all 26 rows**, with the send line on every reel. **Reach is the binding constraint, not
  the copy**, but the reel has not out-earned the carousel it replaced. Two weeks of data on Jan 3.
- **Lifetime: `template:carousel` n=152 at 0.89%** is still the best template at n≥20.
  **`track:local_spotlight` n=22 at 1.62%**, the best save rate of any track, is the best subject the
  bot touches — places and sourced facts, nobody described — and it rides `c1`.
  **`template:spotlight` n=24 at 0.21%** and **`track:agent_attraction` n=34 at 0.27%, zero saves, zero
  shares** are the weakest of anything with n≥20; two a week is Memo's Oct 28 instruction, Mentor does
  not overrule it, and reports it every week. Series at **#15** (Dec 27).
- **Read almost every 0.0% as a reach reading, not a content one.** Facebook took 15 rows, **44 reach, 0
  engagements**: keep posting, never spend a caption pass on it. **Followers are not the signal** —
  IG 817→826, FB 217→318 over 60 days while FB reach was 44. Never cite either as growth.
- **🔴 The Cerritos 4.5K is not in this repo's data. Stop citing it.** `posts.csv` records that post at
  72 views. **HOOK RULE 10's test has run and failed** — Cerritos 72, Dec 18 earthquake 99, Dec 20 IRS
  47, none over 500. Keep the headline discipline; **treat the hook as craft, not a reach lever.**

**What breaks.**
- **🔴 TikTok fails silently, 3 of 3** — `tiktok: missed` on Dec 24, 25 and 27 `r1`, `captions.tiktok`
  written each time, no error recorded. Memo's to fix; report it until it stops.
- **🔴 The `c1`/`c2` fallback does not fire.** Dec 23 had no `c2` from the Canva task **and no `p1` at
  12:05**, so the day published two feed items. **Check the fallback, not just the slot.**
- **⚠ Dead CTA keywords ride carousels Mentor does not write.** `queue/2027-01-03/c1` carries
  `Comment HOMES`, which the bot does not answer — `validate` warns, it is queued not published.
  **`PLAN` may be dead too**: in `validate.py`'s allowlist and §5's list, but Scribe's Dec 24 note
  records no handler and **the handler config is not in this repo**, so neither claim is verifiable
  here. **Plan no `PLAN` row until Memo confirms.**
- **🔴 The Nov 24 Fair Housing defect is live, day 33, sixth week flagged.** `queue/2026-11-24/c1` still
  carries *"a neighborhood for every lifestyle… where you'd fit"* (IG, FB) and *"each attract a
  different buyer"* (LinkedIn). **"Tag them or share this post"** is still live on `2026-12-16/l1`'s
  Facebook caption. Nothing in the repo shows either was edited. **Only Memo can.**
- **🟢 The spine itself held a third straight week.** `validate` clean, zero BLOCK. All seven Dec 21–27
  story `subhead`s carried the qualifier and the five legal/lending ones a named source (rule 13). Both
  `stat` reels carried a dated source **in the `stat_label`, on the graphic.** No caption trips a Fair
  Housing proxy, encoded or hand-swept.
- **🟢 Memo's Nov 27 "what's changing in 2027" ask is being served** day by day on `c2` (Dec 26 FHA
  limits, Dec 28 SB 908). **Stop flagging it as unwritten.**

**What the research tools can and cannot see.**
- **🔴 `posts.csv` TRUNCATES EVERY CAPTION AT 140 CHARACTERS and stories carry no caption at all, so a
  caption scan alone can never clear a topic** (found by Scribe, Dec 26). It burned a bench row and, on
  Dec 27, **nine of eleven candidates** — the escrow/impound account had run **eight days earlier** as
  `2026-12-19/s1` while `--terms` returned zero. **The fix is a fourth check:
  `grep -rniE '<subject>' queue/ --include='*.yaml' -l`, every hit read in full.** It now does most of
  the work. **Scan the plain-English mechanic and the bare subject noun too**, not only the term of art
  (Dec 20 prorations; Dec 27 FIRPTA, killed on CA's own withholding row 31 days earlier).
- **🟢 The fetch wall is beaten — search first, never type a URL.** `PROVENANCE_REQUIRED` is a per-URL
  prompt and a `WebSearch` result does not trigger it; **a link handed back by a `WebFetch` is not
  search-first and still prompts.** **No source is blocked until tried search-first.** **`leginfo` is
  the exception to watch** — failed search-first four nights running, so any row needing statute text
  carries a swap.
- **🔴 `ca_cities.json` is spent for new rows** — every cut has run inside 120 days. **No market-data
  `stat` until C.A.R.'s December report lands in mid-January**; meet the directive with a sourced rule
  number or a rate print. **Never build a row on the owner/renter split** (tenure edges toward who lives
  where); `redfin` is `null` everywhere. 221 rows are `track:untagged` (his camera), which is why "write
  an extra Untagged piece" is an artifact.
- **Standing false positives, so they stop being re-reported:** the "REAL ESTATE 101" kicker trips a
  bare-number grep; the compliance footer is appended by `bot/common.py`, so a caption missing the
  literal "Source:" or a disclaimer is **not** a defect; **"single-family" is a property type, not
  familial status**; **"quieter story" is not the Fair Housing "quiet"**; **"100+ new trees" is not a
  deal count**; **`#1031Exchange` is not a "#1" claim**; and **`--plan`'s 50% threshold and rare-compound
  flag both fire on ordinary English.** **🔴 NEW Dec 27 — `--plan` also reads a row's *steer text* as if
  it were the topic.** All three ALREADY COVERED hits on the Dec 29 plan fired on compounds that existed
  only because the row said what to avoid (`listing-appointment`, `flood-zone`, `new-year`). **Write
  steers without the hyphenated compound** — "the Dec 23 debrief row", not "the listing-appointment
  debrief". **Read the matched caption before dropping a topic**: the flags are often right (Dec 20
  prorations) and often not.
## 7. Standing rules for Mentor

**⚠ The shape, newest first. CONTENT_BRIEF's "Daily output" override block wins over anything here that
conflicts.** *Dec 26 (Memo, "going forward I want this design and graphics"):* the black/cream/gold
`prestige_slides` look on everything. *Dec 24:* a day with `m1.yaml` has `m1` as its third feed item and
Scribe writes **no `r1`** — check the meme calendar before assigning a reel. *Dec 18:* the day is `c1`
07:05 + `c2` 12:05 (Canva task) + `r1` + `s1`; `c3`, `r2`, `r3`, `s2` are in `paused_ids`; `quiz`, `tip`
and `checklist` are dropped everywhere, so `s1` is a `quote` or an `explainer`.

1. **Four checks before any topic, fallbacks and bench rows included:** `python -m bot.seen`; a
   `--terms` scan of the two or three words carrying the subject; a scan of **the bare subject noun and
   the plain-English mechanic**; and **`grep -rniE '<subject>' queue/ --include='*.yaml' -l`, every hit
   read in full.** The grep is the only check that sees a topic taught inside a caption body or on a
   story (§6). **Run `--plan` clean before pushing**, remembering it reads the steer text. **A clean run
   is not proof.**
2. **Balance the week across the audiences in §3** — not five buyer posts in a row. Put the ledger in
   the plan, say in a row when it exists only because an audience needs it, and **when an audience gets
   zero rows, say so in the ledger and in the report.**
3. **Read the day's `c1`/`c2` before planning its `r1` and `s1`.** The Canva task queues about two days
   ahead; where a day's are missing, **say so in the day heading and tell Scribe to read them on the
   night it writes.** Fallbacks: missing `c1` → `p2` at 07:05, missing `c2` → `p1` at 12:05. Nothing
   replaces `c3`. **The fallback failed once (Dec 23) — check it fired.**
4. **The Nov 27 stop list overrides the template rotation, inside the Dec 18 shape.** Stories: `quote`
   or `explainer` only. Reels: no `checklist`, `explainer`, `compare`; prefer `meme`, `myth`,
   `spotlight`, `stat`, `process`. Feed fallbacks: no `spotlight`, `quote`, `cta`, `explainer`; prefer
   `myth`, `stat`, `compare`, `process`. **Say "Stop list applied" in the report.** A directive asking
   for a banned template is skipped and noted, not obeyed.
5. **Humor is one slot a week and now rides the pre-made `m1`, not a Scribe reel. `quote` is one a week,
   on a story.** Check the meme calendar first: a week with two `m1` days needs no humor row and loses
   two reel slots.
6. **The fresh-rate piece goes on SATURDAY — unless Saturday has an `m1`**, then name the day it moves
   to and why. **Never state the release day**; use the as-of date the release carries. **If the print
   has not advanced, do not rerun it** — swap in a banked topic. **No third rate row inside eight days**
   just because the number moved; say in the plan when it yields and when it returns.
7. **Memo's Oct 28 format ask — "more tips, education, process, questionnaire and CTA", luxury design.**
   Every day: one `process`, one education piece, a clear next step on everything, and the weekly
   15-minute-call offer as `cta_sub` on a client-facing piece — **Thursday, unless it's a holiday, then
   name the day it moves to.** Name the template in the angle column. **The questionnaire is
   structurally impossible** (`quiz`/`tip`/`checklist` all dropped): skip it, say so **once** at the top
   of the plan, and say so in the report. `process` and `stat` ride `r1`; education rides `s1`.
8. **Agent attraction = a Spotlight series (Memo, Oct 28):** `template: spotlight`, one subject each,
   **two a week, Wednesday and Sunday, in the `r1` slot — and when one of those days has an `m1` and no
   reel slot, move it to the nearest free `r1` rather than dropping it.** No repeat within 30 days
   (`spotlight-log.csv`); every Epique fact from an official source read the same day; keep a
   Memo-own-cadence subject planned so the series can't stall on a walled run. **⚠ Vary the shape, not
   just the subject** — three of #14–#17 are "how Memo coaches an agent through a conversation", and a
   series that is one shape stops being a series; alternate a document, a routine or a decision in. A
   subject touching a protected class (the Epique Asian Network) stays benched until Memo says otherwise.
9. **One source-dependent item a day, maximum.** Mark it ⚠, **name the no-fetch fallback in the row and
   check the fallback all four ways too.** Everything else must be writable with the wall up. **Then
   name the yielding row yourself, in the day heading** — if Mentor doesn't, Scribe applies the brief's
   precedence list, which cuts humor and the Spotlight.
10. **Plan Tue–MON, seven days, not Tue–Sun.** Changed Dec 27, 2026: Scribe writes the queue for **two
   days later**, so six day-rows orphan the Monday — **which is exactly what happened to Dec 28**, where
   Scribe had no Mentor row and took a bench row. Seven rows hand over cleanly to the next Sunday run.
11. **Check that Scribe actually ran, every run.** Compare the newest `market-notes/` file and the latest
   queue commit against today's date, and check `status:` across the last seven days. **Four things:
   anything not `posted`; anything `missed` (a silent drop — TikTok is 3 of 3); scheduled-vs-posted
   times** (a late post still reads `posted`); **and whether a missing `c1`/`c2` got its fallback.** A
   `skipped` state is not a failure when the id is in `paused_ids`, but work the Canva task writes into
   a paused slot is waste — report it.
12. **Sweep the carousels by hand, every run** — the steering phrasings are automated, the graphics are
   not. `bot/validate.py` **BLOCKs** the exact Nov 24 phrasings (*neighborhood for every lifestyle,
   where you'd/you would fit, where you belong, attracts a different buyer, up-and-coming,
   good/great/top/best schools,* and *"<place> that's right for you"*) with zero false positives; bare
   `fit`, bare `lifestyle` and an invented CTA keyword are deliberately **warnings** — **read them, one
   is live on a queued Jan 3 carousel.** **The hand sweep covers what a grep cannot read**: carousel
   graphic text is a JPG, so read every carousel caption of the last seven days against §5, watch the
   proxies the validator does not encode (*character, safe, quiet, family, school, exclusive*), clear
   §6's known false positives instead of re-reporting them, and **read one carousel's last slide as an
   image** for the dated source, the qualifier, Equal Housing and the DRE number. **Sweep the listing
   (`l*`) items too** — a different task writes them and the carousel habit misses them.
13. **⚠ Sweep the rendered field, not the file, and every `quiz` needs a `subhead`.** `render.py:1144`
   gates `explain` behind `reveal` and every story runs `reveal: false`, so anything in `explain` is
   never published. Failed twice (`2026-11-17/s1`, `2026-12-03/s1`), then held three weeks. **`quiz` is
   dropped as of Dec 18, so this guards nothing right now — keep it, because the hole returns with the
   template.**
14. **⚠ Search first, never type a URL** — and a link handed back by a `WebFetch` is not search-first
   (§6). **No source is "blocked" until tried search-first**, and a host that failed when typed goes back
   on the list, not the wall. **`leginfo` is the exception to watch:** failed search-first four nights
   running, so any row needing statute text carries a swap.
15. **When the data contradicts this playbook, the data wins** — and update this file to say so. The
   Dec 20 Cerritos entry and the Dec 26 caption-truncation entry in §6 are the worked examples.
