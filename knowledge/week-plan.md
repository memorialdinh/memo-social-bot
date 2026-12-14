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

## Week of Tuesday, December 15 – Sunday, December 20, 2026

Written by Mentor on Sunday Dec 13, 2026 (the 4:36pm PT run). **Stop list applied.** Every row below
was run through `python -m bot.seen` **and** a `--terms` keyword scan of `posts.csv` captions
(playbook §7 rule 1 — one call is not a sufficient check). Four candidates were killed in checking
and are recorded at the bottom so they are not re-planned.

**Why Tue–Sun.** Scribe's 7:47pm PT run writes the queue for **two days later**, so tonight's run
writes **Tue Dec 15** and Friday's writes **Sun Dec 20**. `queue/2026-12-14/` is already written and
complete — **do not touch it.** `queue/2026-12-15/` already holds its three carousels; Scribe writes
its two stories tonight.

### 🔴 The day is 3 carousels + 2 stories, and Scribe writes only the two stories

`config.yaml → paused_kinds: [reel]` still stands (Memo, Dec 4 2026). **Every row below is a story.**
`process` and the directive `stat` are stop-listed for stories and are therefore **structurally
impossible every day this week** — skipped, not forgotten, and benched as reels below. **Humor has no
home** (`meme` is reel-only) and **the Spotlight series cannot run**, so **agents get zero rows for
the second week.** Said once here instead of six times in the day headings.

**If Memo lifts the pause**, the bench at the bottom is live immediately — Spotlight #13 and #14, the
humor meme (already written at `queue/2026-12-05/r2.yaml`, never published), a `process` reel and a
`stat` reel. That is the only route back to the four daily requirements.

**If a day's carousels are missing**, the brief's fallback applies — `p2` at 07:05 for a missing `c1`,
`p1` for a missing `c3`. **The `r3` fallback for a missing `c2` is dead under the pause**; use a `p`
post at 12:05 and say so in the report. `post_hours` still starts at 19, so a fallback `p1` is the one
remaining way back into the 7–10pm window.

**Read the day's `c1`–`c3` before writing the stories.** **Dec 15's three are the Del Amo Boulevard
complete-street project in Long Beach, the Brea short-term-rental pilot ordinance, and seller
concession caps by loan type** — so nothing on Dec 15 touches Long Beach street projects, STR permit
caps or concessions. **Dec 16–20's carousels did not exist when this was written** (the queue ends at
Dec 15), so Scribe must read each day's `c1`–`c3` on the night it writes and swap from the banked list
if a story collides.

### What the numbers said this week, and what it changed

- **🔴 The Nov 24 Fair Housing defect is still live, day 19.** `queue/2026-11-24/c1` still carries
  *"Long Beach has a neighborhood for every lifestyle… DM me LONG BEACH and let's talk about where
  you'd fit"* on Instagram (`instagram.com/p/DgJisU0lGoR/`) and Facebook
  (`facebook.com/1152148721145893/posts/1185847777775987`), and *"Belmont Shore, Retro Row and Bixby
  Knolls each attract a different buyer"* on LinkedIn. **Only Memo can edit or delete it.** Fourth
  consecutive week flagged. The validator now blocks this class going forward; it cannot reach back.
- **🟢 Rule 13 held — the first fully clean week on the `reveal: false` hole.** All **seven** `quiz`
  stories Dec 7–13 carried a `subhead`, and each one carried its qualifier and its source in that
  field. The Dec 12 rate quiz put *"7.23% 30-yr fixed, as of Dec 10, 2026. Freddie Mac PMMS. Not
  lending advice."* in the `subhead` — the dated figure in the one field that renders. Rule stands.
- **🟢 The rest of the sweep is clean.** All 21 carousel captions Dec 7–13 are places-and-facts, never
  people. Zero BLOCK hits. The warnings that fired are the known false positives §6 already lists:
  *"single-family home"* (a property type), *"Protect Your Family From Lead in Your Home"* (the EPA
  pamphlet's title), *"the city's exclusive trash hauler"*, and *"quiet time 10 p.m. to 9 a.m."*
  (Anaheim's ordinance, not the Fair Housing "quiet"). `python -m bot.validate` ran clean.
  The Dec 12 `c3-4.jpg` spot-check carried its source, *"General info only, not legal, tax or lending
  advice. Info as of Dec 2026"*, Equal Housing Opportunity and **Memo Dinh | Prestige Luxury Group |
  Epique Realty | DRE #02066757**.
- **🔴 A whole carousel was lost on Dec 7.** `queue/2026-12-07/c2` (the El Segundo short-term-rental
  pilot) is marked `state: missed, detail: "more than 6:00:00 late"` on all three platforms — scheduled
  12:05, never posted. **Dec 7 published four bot items instead of five.** First miss since Nov 29.
- **⚠ `c3` is still late, and the shape changed.** Dec 7 posted **19:16** (131 min); Dec 8 **17:48**
  (43 min, still inside hour 17); Dec 9, 10, 11 and 12 all **18:15** (70 min). `c1` and `c2` land on
  time every day. Playbook §6 settled the cause in December: `publish.yml` runs `*/15` all day and
  GitHub's free-runner throttle delivers one run every 30–45 minutes, which `plan.py` already
  compensates for — **there is no cron to fix.** The lever is to move `c3` to **16:05** so a throttle
  lands it in hour 17 (IG 1.10–1.12× against hour 18 at 0.78–0.86×), or to accept hour 18. **Memo's
  call, not Mentor's or Scribe's** — it changes the 07:05 / 12:05 / 17:05 cadence he set on Nov 25.
- **⚠ "Comment X" is spreading, not shrinking: 10 of 21 carousels this week**, against 7 of 21 last
  week (Dec 8 `c3`, Dec 9 `c1`/`c2`, Dec 10 `c1`/`c2`/`c3`, Dec 11 `c1`/`c2`/`c3`, Dec 12 `c1`). Every
  keyword is a valid one, but **the engagement bot answers DMs**, so those comments may go nowhere.
  **The Canva task writes those captions — Memo's call, not something Scribe can fix.**
- **His own camera is the ceiling, seventh week running.** IG Dec 7–13: his **11 untagged rows took 33
  engagements on 810 reach (4.07%)**; the bot's **29 rows took 8 on 761 (1.05%)**. The Dec 12 morning
  run reel did **246 reach and 8 engagements** — as many engagements as the bot's entire week, from one
  post. Fitness, showing days, escrow wins, family. **The bot cannot make this.**
- **The carousels are still the only bot format that earns.** IG Dec 7–13: **21 feed rows (carousels)
  took 27 of the bot's engagements on 921 reach — 1.29 per item**, against **17 stories at 0.24 per
  item on 338 reach (4 engagements all week)**. Lifetime `template:carousel` is **n=97, 1.0%, 0.5 per
  item** — still above every other template with n≥20. Seventh week of the same reading.
- **⚠ Scribe's entire output is the format that does not convert.** Four engagements from twelve
  stories is the week. This is not a content problem the plan can solve; it is the pause.
- **Facebook returned 1 reach across 17 rows.** Unchanged, still not worth optimising, keep posting.
- **Followers are not the signal:** IG 817 → 825 over the scoring window. Never cite as growth.
- **`knowledge/faq-topics.md` is still empty — tenth run flagged.** The brief's "turn a follower
  question into a piece each day" cannot be met and Scribe will not invent a follower.
- **🟢 Search-first held all week.** No `PROVENANCE_REQUIRED` failure in the Dec 7–13 sources. Every
  one of the 21 carousels cites a host a search handed back. Rule 14 stands.

### Seasonality this week — three of the four calendar items are spent

Playbook §4's December/January items were checked before planning and **most are already burned**, so
they are named here rather than re-planned:

- **Property tax.** Nov 1 and the Dec 10 delinquency both ran (Oct 31, and again Dec 7 `c3`). The Feb 1
  second installment is seven weeks out — too early. **What is still fresh is the Jan 1 lien date**, a
  valuation date rather than a payment date, and it runs **Fri Dec 18 `s1`**.
- **Conforming loan limits.** Published Thu Dec 3 (`$855,400` baseline / `$1,283,100` high-cost
  ceiling). **Spent, struck from the bench.**
- **"Should I wait until spring?"** **Burned** — already on the do-not-plan list.
- **The January listing wave.** The order-of-operations piece ran Dec 8. **Burned.** The January
  register is served obliquely instead by **Sun `s2`**, the no-urgency quote.
- **The holidays themselves** are the one genuinely open seasonal slot and they run **Sat `s2`**.

### Two source-dependent rows all week, both marked ⚠, on different days

- **Fri Dec 18 `s1`** — the Jan 1 lien date. **One source, and it is already in this repo's own recent
  citations**: `boe.ca.gov/proptaxes/pdf/pub29.pdf`, cited by both Dec 9 `c3` and Dec 13 `c3`.
  **Search first if it needs re-reading; never type the host.** No figure, no amount, no deadline —
  the date and what it is for. **No-fetch swap named in the row.**
- **Sat Dec 19 `s1`** — the newest Freddie Mac PMMS print. **Search first**, then fetch the URL the
  results hand back. Last print **7.23% 30-year, as of Dec 10, 2026**; next print due Thu Dec 17, and
  Saturday's queue is written Thursday night, after it. **If it has not advanced past 7.23%, do not
  rerun it** — take the named no-fetch swap. **Never state the release day.**
- **Tue, Wed, Thu and Sun need no fetch at all.** All eight of those rows are definitional.

---

### Tue Dec 15 — first-time buyers and sellers. **`process` and `stat` yield (structural).**

| # | kind | track | angle |
|---|---|---|---|
| s1 | story | buyer_education | `quiz`: your loan is "conditionally approved" — what is still missing, and what does "clear to close" mean when it finally arrives. **The story questionnaire.** Definitional vocabulary piece, **no figure, no rate, no timeline, no claim about any particular file.** `subhead`: "General information, not lending advice. Not a loan offer." CTA `BUYER`. No fetch. |
| s2 | story | seller_education | `explainer` **with a DM keyword CTA**: what a home warranty plan is in a California sale — that it is optional, that it is negotiated between buyer and seller like any other term, and that what it covers and excludes lives in the plan contract. **The day's education piece.** **Name no provider, no brand, no price, and make no claim about what it prevents or pays.** `subhead`: "General information, not legal advice. Coverage varies by plan." CTA `SELLER`. No fetch. |

### Wed Dec 16 — investors and the first inheritor row. **`process` and `stat` yield (structural).**

| # | kind | track | angle |
|---|---|---|---|
| s1 | story | investment | `quiz`: an HOA has a reserve study — what does it actually tell a buyer? (What the association has set aside against what its shared components will cost to replace.) **The story questionnaire** and the week's investor row. **No dollar figure, no percentage, no funding-ratio number, and no claim about any particular association.** `subhead`: "General information, not legal or financial advice. Read the association's own documents." CTA `INVEST`. No fetch. |
| s2 | story | community | `tip`: what an estate sale company does and does not handle when a family clears out an inherited house — and what usually has to be decided before one is called. **The day's education piece** and the **first inheritor/trustee row — it must not be cut.** Gentle and procedural per §3. **No cost figure, no percentage, no company named, no timeline, and no claim about what an estate is required to do.** `subhead`: "General information, not legal or tax advice." No fetch. Banked and checked fresh on Dec 6; re-checked both ways Dec 13. |

### Thu Dec 17 — the weekly 15-minute-call offer. **The education piece yields to the `quote`.**

| # | kind | track | angle |
|---|---|---|---|
| s1 | story | buyer_education | `quiz`: in a California sale, who picks the escrow company? (It is negotiated between buyer and seller, and local custom varies.) **The story questionnaire** and **the day's client-facing piece: keep its own `BUYER` keyword and add `cta_sub: tidycal.com/memorialdinh/15-minute-call`.** Thu Dec 17 is not a holiday, so the offer stays on its day. **No fee figure, no county-by-county claim, no provider named.** `subhead`: "General information, not legal advice. Custom varies by county." No fetch. |
| s2 | story | motivation | `quote` **#1 of 2.** The clarity register: *the question you are embarrassed to ask is the one that costs the most to skip.* **No hype, no "manifest", no "grind", no urgency, no promise about anyone's outcome.** `subhead` keeps it to one plain line. **Deliberately different from Dec 10's "I'm not ready / I don't know my numbers"** — that one was about readiness, this one is about asking. No fetch. |

### Fri Dec 18 — sphere and past clients, and the seller row. **`process` and `stat` yield (structural).**

| # | kind | track | angle |
|---|---|---|---|
| s1 | story | community | `quiz` ⚠: what does the county do on **January 1** that has nothing to do with a bill arriving? (It is the lien date — the date the assessor uses to set the value for the coming tax year.) **The story questionnaire** and the **first sphere/past-client row.** **One source**, already in this repo's recent citations — California State Board of Equalization, Publication 29 — **search first if it needs re-reading, never type the host.** **No amount, no rate, no due date, no exemption figure, no claim about anyone's assessment.** `subhead`: "General information, not tax advice. Source: California State Board of Equalization." **No-fetch swap:** `quiz` on the letter that arrives weeks after closing offering to sell you a certified copy of your grant deed for a fee — what the county recorder actually does. Checked both ways Dec 13 and clean; **do not state a fee amount**, `subhead`: "General information only. Check with your county recorder." |
| s2 | story | seller_education | `explainer` **with a DM keyword CTA**: what "back on market" means when a listing returns after an escrow falls apart — what it does and does not tell a buyer about the house. **The day's education piece.** Banked last week as the Sat swap and **never spent** (the Dec 12 PMMS print advanced, so the real rate row ran) — checked both ways again Dec 13 and clean. **No figure, no claim about why any particular escrow fell apart, no implication about the condition of a relisted home.** `subhead`: "General information, not legal advice." CTA `SELLER`. No fetch. |

### Sat Dec 19 — rate day. **`process` and `stat` yield (structural); the humor slot is gone to the pause.**

| # | kind | track | angle |
|---|---|---|---|
| s1 | story | market_update | `quiz` ⚠: which way the Freddie Mac 30-year fixed weekly average moved in its **newest** print — up, unchanged, or down. **The week's rate row and the one real fetch: search first, then fetch the URL the results hand back** (`www.freddiemac.com/pmms` answered on Dec 5 and Dec 10). **The figure and the as-of date the release carries both go in the `subhead`** — stories have no caption and `explain` does not render, so the `subhead` is the only place a dated number can live. **Never state the release day. State what happened; never where it goes next.** **If the print has not advanced past 7.23% (as of Dec 10, 2026), do not rerun it** — *no-fetch swap:* `quiz` on whether you can tour a home listed "coming soon" before it goes active, and what the status does and does not mean. Checked both ways Dec 13 and clean; no figure, no source needed, `subhead`: "General information only. Rules vary by listing." **The story questionnaire either way.** CTA `RATES`. |
| s2 | story | community | `tip`: the short walk-around before you leave the house empty for a week over the holidays — the main water shutoff, the water heater, the thermostat, holding the mail, and who has a key. **The day's education piece** and the **second sphere/past-client row — it must not be cut.** Seasonal, useful, no pitch. **No cost figure, no product or brand, no contractor recommendation, and no claim about what any of it prevents or about insurance.** `subhead`: "General information only." No fetch. |

### Sun Dec 20 — the second inheritor row. **The education piece yields to the `quote`.**

| # | kind | track | angle |
|---|---|---|---|
| s1 | story | community | `quiz`: a house held in a living trust and a house held in the owner's own name can move very differently after a death — what is the difference the family runs into first? **The story questionnaire** and the **second inheritor/trustee row — it must not be cut.** Gentle, procedural, grief-aware, **not a pitch.** **No statute cite, no timeline, no cost figure, no percentage, no claim about what a court will do, and nothing that reads as telling anyone how to hold title.** `subhead`: "General information, not legal advice. Ask your own attorney." No fetch. |
| s2 | story | motivation | `quote` **#2 of 2.** The empowering register from §2: *someone else's timeline is not information about yours.* Lands the year-end register **without** the burned "wait until spring" angle and **without** urgency about a date. **No hype, no promise, no deadline language.** No fetch. |

---

## The reel bench — live the moment Memo lifts the pause

**Not scheduled.** Checked, written up and ready, so the day the pause lifts Scribe has `r1`/`r2` for
the two reel slots without waiting for a Sunday. **Order of priority: the Spotlight first** (Memo's own
standing instruction), **then the humor meme, then `process` and `stat`**, which restore the two daily
requirements the pause kills.

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | agent_attraction | `spotlight` **#13: what Memo does when an agent on his team has a deal fall apart** — how he gets on the file, what he takes off the agent's plate, and what the agent is expected to do. **Describe only Memo's own practice and name no Epique program, perk, benefit, tool or figure.** **No income language, no "you'll earn", "subject to plan terms" on anything plan-related, never run down another brokerage.** CTA `MATH`. Log to `spotlight-log.csv`. |
| r2 | reel | agent_attraction | `spotlight` **#14: how Memo debriefs a listing appointment with a newer agent afterwards** — what gets reviewed, what the agent writes down, and what changes before the next one. **Memo's own cadence only; no Epique program, perk, benefit, tool or figure.** Same guardrails as #13. CTA `MATH`. Log to `spotlight-log.csv`. |
| r1 | reel | humor | `meme`: the lender who needs one more document the week of closing, and then one more after that. **Already written and rendered at `queue/2026-12-05/r2.yaml` and never published — reuse it rather than rewriting.** Memo is the one gently roasted, the joke is about the process, and **Fair Housing applies to it exactly as to a listing.** No fake stat as a punchline. |
| r2 | reel | buyer_education | `process`: what the title company actually does between an accepted offer and closing day — the sequence, in order. **Restores the daily `process` requirement.** Definitional, no figure, no fetch. |
| r2 | reel | market_update | `stat`: how many homes came newly on the market in October 2026 across the service cities — **Long Beach 236, Torrance 88, Redondo Beach 60, Lakewood 40, Cerritos 36, Gardena 32, Cypress 24, El Segundo 4.** Realtor.com **October 2026** via `ca_cities.json`, **no fetch**. "Realtor.com, Oct 2026" on the graphic. **Restores the directive `stat`.** Describe what happened; no forecast. |

---

## Audience balance across the week (playbook §3 and §7 rule 2)

Twelve rows, all stories, because the pause leaves nothing else.

| Audience | Rows |
|---|---|
| First-time buyers | Tue `s1`, Thu `s1` — **2** |
| Move-up sellers | Tue `s2`, Fri `s2` — **2** |
| Investors | Wed `s1` — **1** |
| Inheritors / trustees | Wed `s2`, Sun `s1` — **2**, and neither may be cut |
| Sphere / past clients | Fri `s1`, Sat `s2` — **2**, up from 1 last week, and neither may be cut |
| Motivation (serves everyone) | Thu `s2`, Sun `s2` — **2** |
| Market (serves buyers and sellers both) | Sat `s1` — **1** |
| **Agents** | **0 — the Spotlight cannot run under the pause.** Benched above. |

**Sphere moves from one row to two this week**, which playbook §7 rule 2 has asked for; **investors
drop from two to one** to pay for it, having had two in each of the last three weeks. **Agents are at
zero for the second week** — a consequence of a twelve-slot week in the one format that cannot carry
the Spotlight, not a choice. **If Memo wants agents served, the carousels and his own camera are the
only places they fit while the pause stands.**

## Directives applied, and which choice each one drove

| Directive (`data/insights.json`, updated Dec 13) | Where it lands |
|---|---|
| "The `stat` template gets shared most. Use it at least once today." | **Structurally impossible and skipped, fifth week running.** `stat` is stop-listed for stories and there is no feed slot Scribe writes. A `stat` reel sits on the bench, ready the day the pause lifts. |
| "Write an extra Untagged piece and one fewer Birthday Club piece." | **The Untagged half is an artifact** — 230 of the scored rows are Memo's own camera posts, which the bot cannot write (playbook §6). The Birthday Club half is applied: no Birthday Club story this week. |
| "Local Spotlight gets saved the most. Write at least one piece built to be saved — a checklist, a number worth keeping, or a comparison." | `checklist` is stop-listed everywhere and `track:local_spotlight` needs a feed slot Scribe does not have. Met instead with **Sat `s2`** (a walk-around worth keeping, in order) and **Wed `s2`** (what to settle before an estate sale company is called) — both saveable without a number. **The local-spotlight track itself rides the carousels, where it is already the best-performing track the bot touches.** |
| "Stop using the `cta` template for now." | No `cta` template anywhere. The weekly offer rides **Thu `s1`** as `cta_sub`. |
| Tip: "Best-performing look: graphite (2.7%). Weakest: aurum (0.1%)." | **Not applied, deliberately.** `design.theme` is never set — the renderer's no-repeat rule is worth more than a theme reading on an account this reach-starved. |

## Banked and checked fresh — use these when a ⚠ item can't be sourced

Run through `bot.seen` **and** a `--terms` caption scan on Dec 13, 2026, both clean. **No source needed
unless marked.**

- The letter that arrives after closing offering to sell you a certified copy of your grant deed for a
  fee, and what the county recorder actually does. *(the Fri `s1` no-fetch swap; **never state a fee amount**)*
- Whether you can tour a home listed "coming soon" before it goes active. *(the Sat `s1` no-fetch swap)*
- What a "cloud on title" is and how it surfaces before closing. **`bot.seen` scored this 60% and the
  caption it matched is unrelated — the Nov 21 Closing Disclosure post. A `--terms` scan of
  `cloud on title|title defect` returned zero. Judged fresh by hand per §7 rule 1.**
- What a lender's rent schedule (Form 1007) is on a small multifamily.
- Typical asking rent against the Census median rent for one city — two different measures of what
  renting costs. *(ZORI Oct 31 2026 against ACS 2020–2024; **both periods on the graphic**; needs a
  feed slot, so it waits for the pause to lift)*
- What the title company actually does between an accepted offer and closing day. *(also the bench
  `process` reel)*

**Needs one source — and search first, never a typed URL:**
- The California automatic homestead exemption and what it protects. *(CA Courts or leginfo. **Do not
  state the amount without the page**, and keep it to what it protects, not who should do what.)*
- The 2027 California law changes and the bills that have passed one house but are not law.
  *(Memo's Nov 27 ask. Still unwritten, seventh week. **Try search-first** — it has unblocked every
  site attempted that way for ten days, and this ask has never been tried that way.)*

**Killed in checking this week — do not re-plan these:**
- **Private mortgage insurance, who it protects.** Nov 3 ran *"the lender's policy protects…"* on title
  insurance and **Nov 22 ran "putting less than 20 percent down does not mean paying mortgage insurance
  for the life of the loan."** Same teaching point twice over. **Burned.**
- **A leased solar system or PPA at sale.** Nov 23 ran *"'The house has solar' is not one fact… panels
  can be owned [or leased]"*. The `--terms` scan missed it because the phrase is "owned or leased", not
  "solar lease". **Burned — and a reminder that the keyword scan is a floor, not a ceiling.**
- **CMA vs appraisal vs an online estimate.** Oct 29 ran *"Online estimates guess. Closed sales don't."*
  **Burned.**
- **What an underwriter looks at after acceptance.** Nov 11 ran the first-72-hours piece. **Burned.**

## Spotlight subjects — frozen at #12 (published Dec 2), series stalled two weeks

**#13 was lost to the pause on Dec 6 and has never been written.** #13 and #14 are on the bench above.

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
installment **and the Dec 10 delinquency date**, what a seller sees when an offer lands, the November
calendar, owner's vs lender's title insurance, days on market and what resets it, median days on
market across Long Beach's ZIPs, **median days on market by SoCal county**, escalation clause vs a
higher offer, the appraisal coming in under the purchase price, the seller credit vs price reduction,
contingent vs pending, months of supply by SoCal county, the Long Beach two-year ZHVI move, the Long
Beach price-cut share as a single-city row, the median price per square foot, what a lender verifies,
cap rate vs cash-on-cash, what happens if the buyer backs out after contingencies are removed, **the
seller rent-back after closing**, **the Transfer Disclosure Statement line-by-line read**, **"as-is"
and the duty to disclose**, **mortgage insurance and the 20-percent myth**, **owned vs leased solar**,
**online estimates vs closed sales**, **the first 72 hours after acceptance**, **the Closing
Disclosure read**, **the five things not to do between acceptance and keys**, **who pays for the
termite report**, **the appraisal contingency**, and everything in `queue/2026-11-02/` through
`queue/2026-12-15/` — which now also includes the eight-city price-cut share, the final walkthrough,
the year-end house file, Spotlight #12, the January listing order of operations, what a DSCR loan is,
rate shopping and credit inquiries, the December clarity quote, the supplemental property tax bill,
the ten-month ZHVI move, close of escrow vs recording, the Dec 3 and Dec 10 PMMS prints, the
one-more-document meme (**written, skipped, unpublished — still reusable**), partition actions among
heirs, who to call first when a house is inherited, the 1031 clocks, the VA funding fee, the LA
County documentary transfer tax, home acquisition debt and the mortgage interest deduction, the
pre-1978 lead disclosure, the escrow-account analysis in January, the gift of equity, occupancy on a
duplex loan, the notice to perform, the step-up in basis, the inherited loan and successor in
interest, the pre-rain walk-around, defensible space, the flood-zone check, and the city-rules
carousels for Redondo Beach, El Segundo, Cypress, Cerritos, Agoura Hills, Aliso Viejo, Alhambra,
Anaheim, Arcadia and Brea.
