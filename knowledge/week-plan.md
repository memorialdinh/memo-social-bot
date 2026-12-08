# Week plan — topics only

**What this is.** The topic calendar for the coming week. Scribe writes the actual copy the night
before publication, with numbers verified that day, so figures are never stale. This file is the
plan; the `queue/` folders are the finished work.

**Memo can edit this file directly** (pencil icon on GitHub) to change, drop or add a topic. Scribe
follows it unless real news breaks, in which case it swaps a topic and notes the swap in its report.

**Rules Scribe applies when following this:**
- One `humor` meme most days.
- **No topic Memo has already posted.** Check `data/posts.csv` captions (his real history, ~200
  posts back to May 2026) for the last 120 days, not just `topic-log.csv`, which only covers this
  bot's own output. Every topic below was checked against that history on Oct 25, 2026.
- Thursday's market piece uses that morning's fresh Freddie Mac PMMS release.
- `laws_and_updates` always waits for Memo's approval — that is automatic, don't change it.
- Stories s1–s3 tease p1–p3. s4 teases a reel. s5 rotates: Birthday Club, a question, a local note.
- The `directives` in `data/insights.json` override the kind mix here (e.g. 3 reels instead of 2).


---

## ⚠ THE RULE BLOCK ABOVE IS PARTLY SUPERSEDED — read these instead

The rules block is kept word for word because Memo edits this file and knows where things are.
Most of its bullets predate the Nov 26 three-carousel cadence, the **Nov 27 stop list** and the
**Dec 4 reel pause**. What Scribe actually does now:

| The old bullet says | What Scribe actually does now |
|---|---|
| "One `humor` meme most days." | **No humor at all until the reel pause lifts.** `meme` is reel-only on the stop list and `config.yaml → paused_kinds: [reel]` skips every reel. The humor meme is benched below, written and ready. |
| "Stories s1–s3 tease p1–p3. s4 teases a reel. s5 rotates…" | **Two stories, and under the pause they are Scribe's entire output.** `s1` is a `quiz`; `s2` carries the education piece. There is no s3–s5. Stop list: stories may only be `quiz`, `tip`, `quote` or `explainer` (and `explainer` only with a DM keyword CTA). |
| "Thursday's market piece uses that morning's fresh Freddie Mac PMMS release." | **The fresh-rate piece is SATURDAY.** Scribe writes two days ahead, so Thursday's queue is written Tuesday night — before the print exists. Saturday's queue is written Thursday night, after it. |
| "directives override the kind mix (e.g. 3 reels instead of 2)" | **The day's shape is fixed by the carousel cadence plus the pause**: `c1`/`c2`/`c3` from the Canva task at 07:05 / 12:05 / 17:05, then `s1` and `s2` from Scribe. **Nothing else.** Directives govern template and track *inside* that, never the count. |

Also standing: the **weekly 15-minute-call offer rides an existing piece as `cta_sub`** — never a `cta`
card. This week it rides **Thu Dec 10 `s1`**.

---

## Week of Tuesday, December 8 – Sunday, December 13, 2026

Written by Mentor on Sunday Dec 6, 2026 (the 4:36pm PT run). Every `r` bench angle below was run
through `python -m bot.seen` and `--plan` ran clean; **every `s` angle was hand-run through
`bot.seen` too** (`--plan` only reads `p`/`r` rows), and all twelve came back fresh against 471
posts from the last 120 days.

**Why Tue–Sun.** Scribe's 7:47pm PT run writes the queue for **two days later**, so tonight's run
writes **Tue Dec 8** and Friday's writes **Sun Dec 13**. `queue/2026-12-06/` and `queue/2026-12-07/`
are already written and complete — **do not touch them.** `queue/2026-12-08/` already holds its
three carousels; Scribe writes its two stories tonight.

### 🔴 The day is 3 carousels + 2 stories, and Scribe writes only the two stories

`config.yaml → paused_kinds: [reel]` (Memo, Dec 4 2026: *"pause the other reels that being post"*).
Dec 4 and Dec 5 each had two reels written, rendered and then **skipped**; Dec 6 and Dec 7 were
written as two-item days. **This plan assumes the pause holds.** Every row below is a story.

**If Memo lifts the pause**, the bench at the bottom of this file is live immediately: Spotlight
#13 and #14, the humor meme (already written at `queue/2026-12-05/r2.yaml`, never published), a
`process` reel and a `stat` reel. That is the only route back to the four daily requirements.

**If a day's carousels are missing**, the brief's fallback applies — `p2` at 07:05 for a missing
`c1`, `p1` for a missing `c3`. **The `r3` fallback for a missing `c2` is dead under the pause**; use
a `p` post at 12:05 instead and say so in the report. **Watch `post_hours`, which still starts at
19** — a fallback `p1` is the one remaining way back into the 7–10pm window.

**Read the day's `c1`–`c3` before writing the stories.** **Dec 8's three are the South Bay Galleria
Phase 2 project in Redondo Beach, the Cypress rent-cap rules under AB 1482, and the pre-1978 lead
disclosure for sellers** — so nothing on Dec 8 touches lead paint, the Galleria or city rent rules
except the `s1` teaser written for them. Dec 9–13's carousels are not known yet: **check them.**

### What the numbers said this week, and what it changed

- **🔴 The Nov 24 Fair Housing defect is still live, day 13.** `queue/2026-11-24/c1` still carries
  *"Long Beach has a neighborhood for every lifestyle… let's talk about where you'd fit"* on
  Instagram and Facebook, and *"Belmont Shore, Retro Row and Bixby Knolls each attract a different
  buyer"* on LinkedIn. **Only Memo can edit or delete it.** Third consecutive week flagged.
- **🔴 A second defect shipped Dec 3 — the `reveal: false` hole again.** `queue/2026-12-03/s1` was a
  credit-inquiry quiz. Its only substantive claim and the CFPB attribution sat in `explain`, which
  `render.py:1144` does not draw on a story with `reveal: false`. What published was a **lending
  question with no source, no as-of date and no "not lending advice" line**, `sources: []` and no
  `subhead`. Same failure as `queue/2026-11-17/s1`. The story has expired, so nothing is live — but
  **six of the week's eight quiz stories carried a `subhead` and two did not**, and the subhead is
  the only field that renders. **New standing rule: every `quiz` story gets a `subhead`, and on any
  legal, tax or lending quiz that subhead carries the qualifier and the source.**
- **Everything else swept clean.** All 21 carousel captions are places-and-facts, not people — the
  Gardena and Cypress local spotlights are exactly the Redondo Beach shape. Every CTA keyword is one
  the engagement bot answers (the Nov 24 "LONG BEACH" miss has not recurred). The Dec 5 `c1-4.jpg`
  spot-check carries its dated source, "not legal, tax or lending advice", Equal Housing Opportunity
  and DRE #02066757. No prediction, no superiority claim, no income language on the Spotlight.
- **The carousels are now the whole bot.** IG Nov 30 – Dec 6: **19 carousel rows took 15 of the
  bot's 21 engagements on 631 of its 1,232 reach** — **0.79 engagements per item against 0.21 for
  stories and 0.33 for the nine reels that ran before the pause.** Lifetime `template:carousel` is
  now **n=61, 1.16%, 0.6 per item**, three times the next template. The finding has held six weeks.
- **⚠ And the pause means Scribe no longer writes anything on the format that works.** Stories are
  100% of Scribe's output and they returned **3 engagements on 319 reach all week**. The bot's own
  writing is confined to the one format that has never converted. This is not a content problem the
  plan can solve.
- **His own camera is still the ceiling, sixth week running.** IG Nov 30 – Dec 6: his **14 untagged
  rows took 88 engagements on 928 reach (9.5%)**; the bot's **42 rows took 21 on 1,232 (1.7%)**. The
  Dec 1 before-and-now fitness reel alone did **292 reach and 40 engagements** — twice the bot's
  whole week, from one post. **The bot cannot make this.**
- **🟢 THE FETCH WALL IS BEATEN, and this is the most useful thing learned in six weeks.**
  `PROVENANCE_REQUIRED` is a **per-URL permission prompt, and a URL handed back by `WebSearch` does
  not trigger it.** Dec 3 unblocked the FHFA release on the 17th attempt; Dec 4 unblocked the LA
  County supplemental tax pages after five previous failures; Dec 5 and Dec 6 landed PMMS and IRS
  Form 8824 the same way. The Dec 7 run's two failures were both **typed hostnames**
  (`ttc.lacounty.gov`, `elsegundo.gov`). **Never type a `.gov` URL from memory or build one by
  editing a path you have seen. Search first, fetch the URL the results hand back.**
- **⚠⚠ The FHFA ask is spent.** The 2027 conforming limits published Thu Dec 3 (`r2`): baseline
  one-unit **$855,400**, high-cost ceiling **$1,283,100**. **Struck from the bench** — fifteen runs
  of standing instruction, now done.
- **⚠ `c3` is still ~70 minutes late, every single day.** Nov 30 through Dec 5, six for six:
  scheduled 17:05, posted **18:15–18:16**, while `c1` (07:05 → 07:15) and `c2` (12:05 → 12:16) land
  on time. The publisher has no run in the 17:00 hour. IG hour 17 reads **1.10–1.12×** against hour
  18 at **0.78–0.86×**. A third of the feed lands in a weak hour every day. **Config is Memo's.**
- **⚠ Seven of 21 carousels said "Comment X" where the rest said "DM me 'X'."** Every keyword is a
  valid one, but the engagement bot answers DMs. Those comments may be going nowhere. **Memo's
  call** — the Canva task writes those captions, not Scribe.
- **🟢 Publishing was otherwise clean.** Nothing missed Nov 30 – Dec 5. Dec 2's missing `c2` took
  the `r3` fallback correctly at 12:05. Dec 5 `s2` posted to Instagram at 11:15 against a 10:10
  schedule — one occurrence, watch it.
- **`data/market/ca_cities.json` still carries Realtor.com through October 2026** and Zillow
  ZHVI/ZORI through Oct 31 2026. Under the pause there is **no story template that can carry a
  `stat`**, so none of it is usable this week. **Never build a row on the owner/renter split.**
- **`knowledge/faq-topics.md` is still empty — ninth run flagged.** The brief's "turn a follower
  question into a piece each day" cannot be met and Scribe will not invent a follower.

### What the pause costs, named once instead of repeated every day

Four daily requirements (`process`, education, questionnaire, directive `stat`) have two story slots
to live in, and the stop list bars `process` and `stat` from a story entirely.

- **The questionnaire rides `s1` as a `quiz` every day.** It is the one requirement with a legal home.
- **The education piece rides `s2`**, except Thu and Sun where it yields to the week's `quote`.
- **`process` and the directive `stat` are structurally impossible every day this week.** Skipped,
  not forgotten — both are on the bench as reels. This is the fourth week running for the `stat`.
- **The Spotlight series is frozen at #12.** `template: spotlight` is not one of the four story
  templates, so agent attraction cannot run at all under the pause. **Agents get zero rows this
  week.** #13 and #14 are written up on the bench; only Memo lifting the pause starts them again.
  Downgrading the series into a story would spend a scarce slot on the account's weakest track
  (`template:spotlight` n=21 at 0.1%), so it is benched rather than weakened.
- **Two `quote` stories this week, not one** — a deliberate change from playbook §7 rule 5. The
  pause removed the humor slot, so without a second non-educational piece the week is twelve
  straight teaching stories, and §2 says a feed that is all one note stops working. Ten of the
  twelve rows are still educational, so the floor is not touched. Recorded in playbook §6.

### One fetch all week, marked ⚠ — and it is Saturday

- **Sat Dec 12 — the newest Freddie Mac PMMS print.** **Search first**, then fetch the URL the
  results hand back; `www.freddiemac.com/pmms` answered on Dec 5. Last print **7.21% 30-year /
  6.50% 15-year, as of Dec 3, 2026**; next print due Thu Dec 10. **If it has not advanced past
  7.21%, do not rerun it** — take the named no-fetch swap in the row.
- **Tue, Wed, Thu, Fri and Sun need no fetch at all.** Every one of those ten rows is definitional
  or seasonal with no figure, so a fully walled run still writes the week.

---

### Tue Dec 8 — investors and first-time buyers. **`process` and `stat` yield (structural).**

| # | kind | track | angle |
|---|---|---|---|
| s1 | story | investment | `quiz` teaser for the day's `c2` (Cypress rent rules): which California law sets a statewide cap on how much the rent on a covered rental can go up in a year. Options AB 1482 / Prop 13 / Costa-Hawkins. **The story questionnaire.** **No percentage, no dollar figure** — `explain` does not render on a `reveal: false` story, so a figure has nowhere safe to live. **`subhead` carries "General information, not legal advice" and the source**, and the source is the same official page `c2` was written from this morning. No fetch. |
| s2 | story | buyer_education | `explainer` **with a DM keyword CTA**: why a fixed-rate mortgage payment can change in January — the annual escrow account analysis, what a shortage or a surplus does to the monthly amount, and why the rate never moved. **The day's education piece.** Definitional, **no figure, no percentage**, no fetch. **"General information, not lending or tax advice. Not a loan offer." in `subhead`.** |

### Wed Dec 9 — sellers and the first inheritor row. **`process` and `stat` yield (structural).**

| # | kind | track | angle |
|---|---|---|---|
| s1 | story | seller_education | 🔴 **THIS ROW WAS BURNED AND IS DEAD — do not write it, and do not re-plan it.** The angle was "does selling as-is remove the seller's duty to disclose". Memo published **"'As-is' doesn't mean buy it blind" on Instagram and Facebook on Oct 22, 2026, and on Instagram Sep 23** — 48 days inside the 120-day window — and `CONTENT_BRIEF` already lists `"as-is" and disclosures` as burned. `bot.seen` returned `fresh` on the full sentence and **missed it**; a keyword scan of `posts.csv` caught it at once (see playbook §7 rule 1, rewritten Dec 7). **WRITTEN INSTEAD on Dec 7:** `quiz` — *why a seller orders a pre-listing inspection before going on the market, and what it changes about how repairs get negotiated.* Same track, same template, same job as the questionnaire, no fetch; zero hits on a `pre-?listing\|inspection before` scan. `subhead`: "General information, not legal advice. Every house and every sale is different." CTA `SELLER`. **This spent the Sat Dec 12 no-fetch fallback — replaced in that row below.** |
| s2 | story | community | `tip`: what "step-up in basis" means when you inherit a house, and why the date of death is the date that matters. **The day's education piece** and the **first inheritor/trustee row — it must not be cut.** Gentle and procedural per §3. **No figure, no rate, no threshold, no deadline, no statute cite** — the concept is the piece. **`subhead`: "General information, not tax advice. Ask your own CPA."** No fetch. |

### Thu Dec 10 — the weekly 15-minute-call offer. **The education piece yields to the `quote`.**

| # | kind | track | angle |
|---|---|---|---|
| s1 | story | buyer_education | `quiz`: a relative sells you their home for less than it is worth — what is the difference called? (A gift of equity.) **The story questionnaire** and **the day's client-facing piece: keep its own `BUYER` keyword and add `cta_sub: tidycal.com/memorialdinh/15-minute-call`.** **No figure, no tax threshold, no lender overlay.** **`subhead`: "General information, not tax or lending advice."** No fetch. |
| s2 | story | motivation | `quote` **#1 of 2.** The clarity register: *"I'm not ready" and "I don't know my numbers" are not the same sentence.* **No hype, no "manifest", no "grind", no promise about anyone's outcome, no urgency about December.** `subhead` keeps it to one plain line. No fetch. |

### Fri Dec 11 — investors and sellers. **`process` and `stat` yield (structural).**

| # | kind | track | angle |
|---|---|---|---|
| s1 | story | investment | `quiz`: you buy a duplex and live in one of the two units — is that an owner-occupied loan or an investment loan? **The story questionnaire** and the second investor row. **No rate, no down-payment figure, no ratio** — the distinction is the piece. **`subhead`: "General information, not lending advice. Not a loan offer."** No fetch. |
| s2 | story | seller_education | `explainer` **with a DM keyword CTA**: what a Natural Hazard Disclosure report tells a buyer, and who orders it in a California sale. **The day's education piece.** **No statute cite, no cost figure, no zone name applied to any specific address.** **`subhead`: "General information, not legal advice."** No fetch. |

### Sat Dec 12 — rate day. **`process` and `stat` yield (structural); the humor slot is gone to the pause.**

| # | kind | track | angle |
|---|---|---|---|
| s1 | story | market_update | `quiz` ⚠: which way the Freddie Mac 30-year fixed weekly average moved in its **newest** print — up, unchanged, or down. **The week's one fetch: search first, then fetch the URL the results hand back** (`www.freddiemac.com/pmms` answered Dec 5; then `freddiemac.gcs-web.com/news-releases`, then `globenewswire.com`). **The as-of date the release carries goes in the `subhead`, with the figure** — stories have no caption and `explain` does not render, so the `subhead` is the only place a dated number can live. **Never state a release day.** State what happened; **never where it goes next.** **If the print has not advanced past 7.21% (as of Dec 3, 2026), do not rerun it** — ~~*no-fetch swap:* the pre-listing inspection quiz~~ **SPENT on Wed Dec 9** (it replaced the burned row in that day's `s1`). **New no-fetch swap:** `quiz` on what **"back on market"** means when a listing returns after an escrow falls apart — what it does and does not tell a buyer about the house. Checked **both ways** on Dec 7 and clean: `bot.seen` clear, and zero hits on a `back on market|fell out of escrow` scan of `posts.csv`. No figure, no source needed, `subhead`: "General information, not legal advice." **The story questionnaire either way.** |
| s2 | story | community | `tip`: the three things a homeowner walks around and checks before the first real rain of the season — roof and gutter drainage, where water runs away from the foundation, and the water heater. **The day's education piece** and the **week's sphere/past-client row — it must not be cut.** Useful, seasonal, no pitch. **No cost figure, no contractor recommendation, no claim about what any of it prevents.** No fetch. |

### Sun Dec 13 — the second inheritor row. **The education piece yields to the `quote`.**

| # | kind | track | angle |
|---|---|---|---|
| s1 | story | community | `quiz`: why the sale of an inherited house can run differently from an ordinary sale — court confirmation. **The story questionnaire** and the **second inheritor/trustee row — it must not be cut.** Gentle and procedural, grief-aware, **not a pitch.** **No statute cite, no timeline, no cost figure, no percentage, and no claim about what a court will do.** **`subhead`: "General information, not legal advice. Ask your own attorney."** No fetch. |
| s2 | story | motivation | `quote` **#2 of 2.** The clarity register, and the empowering one from §2: *knowing you are not ready yet is also an answer — waiting on purpose is a decision, not a failure.* **No hype, no urgency, no promise.** This is the register that says "don't buy yet" out loud. No fetch. |

---

## The reel bench — live the moment Memo lifts the pause

These are **not** scheduled. They are checked, written up and ready, so that the day the pause lifts
Scribe has `r1`/`r2` to put in the two reel slots without waiting for a Sunday. **Order of priority:
the Spotlight first (it is Memo's own standing instruction), then the humor meme, then `process` and
`stat`, which restore the two daily requirements the pause kills.**

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | agent_attraction | `spotlight` **#13: what Memo does when an agent on his team has a deal fall apart** — how he gets on the file, what he takes off the agent's plate, and what the agent is expected to do. **Describe only Memo's own practice and name no Epique program, perk, benefit, tool or figure** — that is what makes it writable with the wall up. **No income language, no "you'll earn", "subject to plan terms" on anything plan-related, never run down another brokerage.** Speaks to all licensed agents, wherever licensed. CTA `MATH`. Log to `spotlight-log.csv`. |
| r2 | reel | agent_attraction | `spotlight` **#14: how Memo debriefs a listing appointment with a newer agent afterwards** — what gets reviewed, what the agent writes down, and what changes before the next one. **Memo's own cadence only; no Epique program, perk, benefit, tool or figure.** Same guardrails as #13. CTA `MATH`. Log to `spotlight-log.csv`. |
| r1 | reel | humor | `meme`: the lender who needs one more document the week of closing, and then one more after that. **Already written and rendered at `queue/2026-12-05/r2.yaml` and never published — reuse it rather than rewriting.** Memo is the one gently roasted, the joke is about the process, and **Fair Housing applies to it exactly as to a listing.** No fake stat as a punchline. |
| r2 | reel | buyer_education | `process`: what the title company actually does between an accepted offer and closing day — the sequence, in order. **Restores the daily `process` requirement.** Definitional, no figure, no fetch. |
| r2 | reel | market_update | `stat`: how many homes came newly on the market in October 2026 across the service cities — **Long Beach 236, Torrance 88, Redondo Beach 60, Lakewood 40, Cerritos 36, Gardena 32, Cypress 24, El Segundo 4.** Realtor.com **October 2026** via `ca_cities.json`, **no fetch**. "Realtor.com, Oct 2026" on the graphic. **Restores the directive `stat`.** Describe what happened; no forecast. |

---

## Audience balance across the week (playbook §3 and §7 rule 2)

Twelve rows, all stories, because the pause leaves nothing else.

| Audience | Rows |
|---|---|
| First-time buyers | Tue `s2`, Thu `s1` — **2**, plus Sat `s1` which serves buyers and sellers both |
| Move-up sellers | Wed `s1`, Fri `s2` — **2** |
| Investors | Tue `s1`, Fri `s1` — **2** |
| Inheritors / trustees | Wed `s2`, Sun `s1` — **2**, and neither may be cut |
| Sphere / past clients | Sat `s2` — **1**, plus whatever the carousels carry |
| Motivation (serves everyone) | Thu `s2`, Sun `s2` — **2** |
| Market (serves buyers and sellers both) | Sat `s1` — **1** |
| **Agents** | **0 — the Spotlight cannot run under the pause.** Benched above. |

**Inheritors, investors and sellers each get two for the first time** (playbook §7 rule 2 has asked
for this for five weeks). **Sphere is the thin one again at a single row**, and agents are at zero.
Both are consequences of a twelve-slot week in the one format that cannot carry the Spotlight.
**If Memo wants the sphere and agents served, the carousels and his own camera are where they fit.**

## Directives applied, and which choice each one drove

| Directive (`data/insights.json`, updated Dec 6) | Where it lands |
|---|---|
| "The `stat` template gets shared most. Use it at least once today." | **Structurally impossible and skipped, fourth week running.** `stat` is stop-listed for stories and there is no feed slot Scribe writes. A `stat` reel sits on the bench, ready the day the pause lifts. |
| "Write an extra Untagged piece and one fewer Birthday Club piece." | **The Untagged half is an artifact** — 221 of the scored rows are Memo's own camera posts, which the bot cannot write (playbook §6). The Birthday Club half is applied: no Birthday Club story this week. |
| "Write at least one piece built to be saved — a checklist, a number worth keeping, or a comparison." | `checklist` is stop-listed everywhere. Met with **Sat `s2`** (three things to check, in order) and **Tue `s2`** (why the payment moved), both of which are worth keeping without a number. |
| "Stop using the `cta` template." | No `cta` template anywhere. The weekly offer rides **Thu `s1`** as `cta_sub`. |
| Tip: "Best-performing look: graphite (2.9%). Weakest: aurum (0.1%)." | **Not applied, deliberately.** `design.theme` is never set — the renderer's no-repeat rule is worth more than a theme reading on an account this reach-starved. |

## Banked and checked fresh — use these when a ⚠ item can't be sourced

Run through `bot.seen` on Dec 6, 2026 and fresh. **No source needed unless marked.**

- Why a seller orders an inspection before listing and what it changes about how repairs get
  negotiated. *(the Sat `s1` no-fetch swap)*
- What an estate sale company does and does not handle when a family clears out an inherited house.
- What the title company actually does between an accepted offer and closing day. *(also the bench `process` reel)*
- Typical asking rent against the Census median rent for one city — two different measures of what
  renting costs. *(ZORI Oct 31 2026 against ACS 2020–2024; **both periods on the graphic**; needs a
  feed slot, so it waits for the pause to lift)*
- What a lender's rent schedule (Form 1007) is on a small multifamily.

**Needs one source — and search first, never a typed URL:**
- The California automatic homestead exemption and what it protects. *(CA Courts or leginfo. **Do not
  state the amount without the page**, and keep it to what it protects, not who should do what.)*
- The 2027 California law changes and the bills that have passed one house but are not law.
  *(Memo's Nov 27 ask. Still unwritten. **Try search-first** — it has unblocked four sites in four
  runs, and this ask has never been attempted that way.)*

**Struck this week:** the 2027 conforming loan limits (**published Thu Dec 3** — baseline $855,400,
high-cost ceiling $1,283,100); Prop 19's 55-and-over base-year transfer (ran Dec 1 `c2`); the
mortgage interest deduction limit (ran Dec 7 `s2`); the 1031 clocks (ran Dec 6).

## Spotlight subjects — frozen at #11 published, #12 published Dec 2, series stalled

Series last published **#12, the weekly accountability check-in (Wed Dec 2)**. **#13 was lost to the
pause on Dec 6 and never written.** #13 and #14 are on the bench above.

**Burned, do not repeat within 30 days:** the AI toolkit, the brokerage comparison calculator, the
RevShare calculator, the team calculator, lead and marketing programs and the technology fee, stock
awards / Double Stock Award / Power Award / declining caps / 401(k), Power Coaching and Forever
Mentorship, CliqueOffers, Power Academy, transaction and compliance support, Power Summit, the cap
and fees after cap, agent benefits and health insurance, the first 30 days with Memo's team (#9),
Power Wednesday (#10), Arbres and the tree-per-sale programme, the four questions worth asking any
brokerage (#11), and **the weekly accountability check-in (#12, Dec 2)**.

**Left unused:** local meetups and culture, and **the Epique Asian Network** — which is real and
fresh, and is **held back again on purpose.** It needs an official Epique page read the same day, it
must describe a professional network for agents and say **nothing about anyone's national origin**,
and it must never imply what languages Memo speaks. With a Fair Housing defect still live from
Nov 24, this is not the week to write the one Spotlight whose subject touches a protected class.
**Keep it benched until Memo says otherwise.**

## Burned — already covered, do not plan

On top of the list in CONTENT_BRIEF: price per square foot, "is the price negotiable", "price vs
terms vs timing on an offer", "should I wait until spring", HOA dues, rate locks, how co-buyers hold
title, what a quitclaim deed does, price bands and search filters, escrow week by week, the seller
net sheet, earnest money, discount points, the Homeowners' Exemption, special assessments, the
sell-first myth, the five numbers before a rental offer, 30-year vs 15-year, the Nov 1 property tax
installment **and the Dec 10 delinquency date** (ran Oct 31 and again on Dec 7 `c3`), what a seller
sees when an offer lands, the November calendar, owner's vs lender's title insurance, days on market
and what resets it, median days on market across Long Beach's ZIPs, **median days on market by SoCal
county**, escalation clause vs a higher offer, the appraisal coming in under the purchase price, the
seller credit vs price reduction, contingent vs pending, months of supply by SoCal county, the Long
Beach two-year ZHVI move, the Long Beach price-cut share as a single-city row, the median price per
square foot, what a lender verifies, cap rate vs cash-on-cash, what happens if the buyer backs out
after contingencies are removed, **the seller rent-back after closing (Nov 12)**, **the Transfer
Disclosure Statement line-by-line read (Nov 27)**, and everything in `queue/2026-11-02/` through
`queue/2026-12-08/` — which now also includes the eight-city price-cut share, the final walkthrough,
the year-end house file, Spotlight #12, the January listing order of operations, what a DSCR loan is,
rate shopping and credit inquiries, the December clarity quote, the supplemental property tax bill,
the ten-month ZHVI move, close of escrow vs recording, the Dec 3 PMMS print at 7.21%, the
one-more-document meme (**written, skipped, unpublished — still reusable**), partition actions among
heirs, who to call first when a house is inherited, the 1031 clocks, the VA funding fee, the LA
County documentary transfer tax, the Redondo Beach / El Segundo / Cypress city-rules carousels, the
Gardena and Cypress local spotlights, the Normandie Crossing and South Bay Galleria projects, home
acquisition debt and the mortgage interest deduction, and the pre-1978 lead disclosure.
