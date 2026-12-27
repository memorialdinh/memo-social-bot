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
Most of its bullets predate the Nov 26 carousel cadence, the **Nov 27 stop list** and the
**Dec 18 growth plan**. What Scribe actually does now:

| The old bullet says | What Scribe actually does now |
|---|---|
| "One `humor` meme most days." | **One humor meme a week, on Saturday, in the `r1` reel slot.** `meme` is reel-only on the stop list, and the Dec 18 plan brought reels back, so humor has a home again for the first time since Dec 4. This week it is **Sat Dec 26**. |
| "Stories s1–s3 tease p1–p3. s4 teases a reel. s5 rotates…" | **One story, `s1`.** `s2`–`s5` do not exist (`paused_ids: [c3, r2, r3, s2]`). The Dec 18 plan **dropped `quiz`, `tip` and `checklist` everywhere**, so `s1` is a `quote` or an `explainer`, nothing else. |
| "Thursday's market piece uses that morning's fresh Freddie Mac PMMS release." | **The fresh-rate piece is normally SATURDAY** (Scribe writes two days ahead, so Saturday's queue is written Thursday night, after the print). **It yields this week — see the rate note below.** |
| "directives override the kind mix (e.g. 3 reels instead of 2)" | **The day's shape is fixed by the Dec 18 growth plan**: `c1` 07:05 + `c2` 12:05 from the Canva task, then **`r1` (one hook reel) and `s1` (one story)** from Scribe. **Nothing else.** Directives govern template and track *inside* that, never the count. |

Also standing: the **weekly 15-minute-call offer rides an existing piece as `cta_sub`** — never a `cta`
card. **Thursday Dec 24 is Christmas Eve, so this week the offer moves to Tue Dec 22 `s1`.**

---

## Week of Tuesday, December 22 – Sunday, December 27, 2026

Written by Mentor on Sunday Dec 20, 2026 (the 4:36pm PT run). **Stop list applied.** Every row below
was run through `python -m bot.seen` **and** a `--terms` keyword scan **and** a bare-subject-noun scan
of `posts.csv` captions (playbook §7 rule 1). **Five candidates were killed in checking** and are
recorded at the bottom so they are not re-planned.

**Why Tue–Sun.** Scribe's 7:47pm PT run writes the queue for **two days later**, so tonight's run
writes **Tue Dec 22** and Friday's writes **Sun Dec 27**. `queue/2026-12-21/` is already written and
complete — **do not touch it.** `queue/2026-12-22/` already holds `c1` and `c2`; Scribe writes its
`r1` and `s1` tonight.

### The day is 2 carousels + 1 reel + 1 story, and Scribe writes the reel and the story

The Dec 18 growth plan (`config.yaml`, Memo): `paused_kinds: []`, `paused_ids: [c3, r2, r3, s2]`.
**Every `r1` and `s1` row below is Scribe's.** `c1` and `c2` come from the Canva carousel task, which
Mentor does not control — where they are already queued they are named in the day heading so the reel
and the story don't collide; where they are not, **Scribe must read that day's `c1`/`c2` on the night
it writes** and take a bench row if a topic repeats.

**Three standing requirements and where they land this week.** `process` rides **Thu Dec 24 `r1`**.
The education piece rides `s1` every day except Thursday. **The questionnaire is structurally
impossible all week** — `quiz`, `tip` and `checklist` are dropped everywhere by the Dec 18 plan, and
they were the only questionnaire templates. Skipped, not forgotten; said once here instead of six
times in the day headings.

**Every row carries a send line (HOOK RULE 9) and one DM keyword.** Sends are still the account's
measured gap. Scribe is already doing this on every reel it writes — keep it.

### What the numbers said this week, and what it changed

- **🔴 The Nov 24 Fair Housing defect is still live, day 26.** `queue/2026-11-24/c1` still carries
  *"Long Beach has a neighborhood for every lifestyle… DM me LONG BEACH and let's talk about where
  you'd fit"* on Instagram (`instagram.com/p/DgJisU0lGoR/`) and Facebook
  (`facebook.com/1152148721145893/posts/1185847777775987`), and *"Belmont Shore, Retro Row and Bixby
  Knolls each attract a different buyer"* on LinkedIn. Nothing in the repo shows it was edited or
  taken down. **Only Memo can delete or edit it.** Fifth consecutive week flagged.
- **🔴 "Tag them or share this post" is live on Facebook.** `queue/2026-12-16/l1` (the Winchester
  listing) ends its Facebook caption *"Know someone who's been priced out of 5 bedrooms closer to the
  coast? Tag them or share this post."* **HOOK RULE 9 bans tag-a-friend outright** — Meta treats it as
  engagement bait and demotes the post. The "priced out of … closer to the coast" framing is also the
  shape §5 warns about (matching a person to a geography); it is about budget, not a protected class,
  so it is not a Fair Housing breach, but it should be reworded, not repeated. **The listing task
  writes these captions — Memo's call, not Scribe's.**
- **🟢 The rest of the compliance sweep is clean.** All 18 published carousel captions Dec 14–20 are
  places-and-facts, never people. `python -m bot.validate` ran clean, zero BLOCK hits. Every number
  carries a dated source. Every story `subhead` carried its qualifier, and the five `quiz` stories
  (Dec 14–18, before the template was dropped) each carried the source there too — **rule 13 held for
  a second week.** The Dec 19 `c1-4.jpg` spot-check carried *"Source: IRS.gov, Topic no. 701 (Nov
  2026)"*, *"General info only, not legal, tax or lending advice. Info as of Dec 2026"*, Equal Housing
  Opportunity and **Memo Dinh | The Prestige Luxury Group | Epique Realty | DRE #02066757**.
- **🟢 Nothing was dropped this week.** No `missed` state anywhere Dec 14–20; the Dec 7 El Segundo
  drop did not recur. The three `skipped` items (Dec 18 `c3`, Dec 19 `c3`, Dec 19 `s2`) are
  `paused_ids` working as intended, not failures. **`c3` is gone and the lateness finding retires with
  it.** One piece of waste: the Canva task still queued a `c3` for Dec 20 that the publisher will
  skip.
- **🔴 The Cerritos 4.5K does not exist in this repo's data.** `data/posts.csv`, synced
  2026-12-20T09:57, records `queue/2026-12-16/c1` at **72 views, 27 reach, 2 engagements**, and
  `insights.json`'s `top_posts` does not list it. The HOOK RULES were written on a 4.5K figure that
  nothing readable here supports. **HOOK RULE 10's own test has now run:** the three surprise-headline
  carousels since are Cerritos (72 views), Dec 18 earthquake (99) and Dec 20 IRS 14-day (47). **None
  cleared 500.** Keep the headline discipline — it costs nothing and the banned headlines really are
  dull — but **stop planning around the hook as a reach lever**, and stop citing 4.5K.
- **🟢 NEW — real listings are the best thing the bot publishes.** Dec 16 `l1` (*"5 bedrooms. Under
  $650K. Southwest Riverside County."*) took **4 engagements on 69 reach, 110 views** and Dec 17 `l3`
  took **3 on 51, 109 views** — the week's two best bot items, from two posts, against **7
  engagements from 18 carousels**. `template:listing` is n=3 at 1.93% and `theme:custom` n=5 at 2.34%,
  the highest of anything in `insights.json`, though under the n≥4 bar it flags as unmeasurable.
  **A real address with a price and a specific hook beats every piece of education the bot writes.**
- **His own camera is the ceiling, eighth week running, and the gap widened.** IG Dec 14–20: his **18
  untagged rows took 103 engagements on 1,370 reach (7.5%)**; the bot's **34 rows took 12 on 978
  (1.2%)**. Last week was 37 on 905. The Dec 20 10K-run reel is the single biggest item on the
  account. **The bot cannot make this; only Memo can.**
- **The reels are back and the first two did nothing yet.** Dec 19 `r1` (PMMS stat) **26 reach, 0
  engagements**; Dec 20 `r1` (Spotlight #13) **2 reach, 0 engagements** seven hours after posting.
  **Two items is not a reading.** Memo asked to measure the change from Dec 20 on **reach per item and
  sends per reach**, not item counts — next Sunday is the first week that can answer it.
- **⚠ "Comment X" is down but not gone: 8 of 18 carousels**, against 10 of 21 last week. Every keyword
  is valid, but the engagement bot answers DMs, so those comments may go nowhere. **The Canva task
  writes them — Memo's call.**
- **⚠ The send line is on every reel and almost no carousel.** All three reels Scribe has written
  under HOOK RULE 9 carry one (*"Send this to whoever is shopping for a loan this month"*). Of the two
  carousels queued since the rule, **one does** (Dec 20 `c2`) and one carried a comment question
  instead. Sends are the stated gap — **the Canva task needs the line too.**

### Seasonality this week — the calendar is nearly spent, and one ask is eight weeks old

- **Property tax.** Nov 1 and Dec 10 both ran. **Jan 1 lien date ran Dec 18.** The **Feb 1 second
  installment** is the next live one and is ~6 weeks out — **plan it for the week of Jan 12**, not now.
- **Conforming loan limits.** Published Dec 3. **Spent.**
- **"Should I wait until spring?"** and **the January listing wave** (order-of-operations, Dec 8) are
  both **burned.** The January register is served obliquely by **Thu `s1`**, the no-urgency `quote`.
- **The holidays** ran Dec 19 `s2` (the travel walk-around). This week the holiday register rides
  **Thu's quote** and **Fri `s1`** (a recast is a year-end-bonus question).
- **🔴 Memo's Nov 27 ask — "what's changing in 2027, and bills passed but not law" — is eight weeks
  unwritten.** It needs a carousel, not a story, and **Jan 1, 2027 is the effective date for most
  California chaptered bills.** `c2` is the laws slot every day. **The week of Dec 28 should open with
  a Jan-1-2027 effective-date roundup on `c2`.** Flagged here because the Canva task, not Scribe, owns
  that slot.

### Two source-dependent rows, marked ⚠, on different days

- **Sun Dec 27 `s1`** — the California revocable transfer on death deed. **Search first, never type a
  host** (CA Courts self-help, or leginfo for Prob. Code §5600 et seq.). **No fee figure, no form
  number stated without the page, nothing that reads as advice on how anyone should hold title.**
  **No-fetch swap named in the row.**
- **Tue Dec 22 `r1`** — the FHA 203(k) Limited repair cap. **Search first, never type the host**
  (HUD's own 203(k) page, or the 4000.1 handbook). **Do not state the figure without the page**, and
  put it with its as-of date in the `stat_label`. **No-fetch swap named in the row.**
- **The other ten rows need no fetch at all** — all definitional.
- **`data/market/ca_cities.json` is effectively spent for new rows.** It regenerated 2026-12-18 with
  Realtor.com through **Nov 2026** and ZHVI/ZORI through **Nov 30, 2026**, but every cut of it has now
  run inside 120 days: active listings, price-cut share, ZHVI moves, asking rent, median year built
  and the SoCal county medians. **Do not plan a city or county number this week** — see Killed in
  checking. It comes back when C.A.R.'s December report lands in mid-January.

---

### Tue Dec 22 — first-time buyers. **Carries the 15-minute offer (moved off Christmas Eve).**

Already queued: `c1` = no automatic 3-day right to cancel a purchase; `c2` = SB 1296, the rental pet
policy law. **Nothing below touches cancellation rights, contingency removal or rental pet rules.**

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | buyer_education | `stat` ⚠: **the FHA 203(k) Limited loan — one number worth keeping.** A buyer can roll a capped amount of repair cost into the purchase loan itself instead of finding cash after closing. **The cap, and the as-of date, come from HUD's own page read that day and go in the `stat_label`, not only the caption** (§5). **Search first, never type the host.** **Spends the `stat` directive** — the first week since Nov 29 one is structurally possible, because the reel slot came back. **No rate, no payment example, no lender named, no claim that any buyer or property will qualify** — eligibility and the consultant/contractor rules live with the lender. Serves the 1950s–60s housing stock he actually sells. Send line: "Send this to whoever keeps walking out of houses that need work." CTA `BUYER`. **No-fetch swap:** `myth` — **an expired listing can still owe a commission** (the protection period in a listing agreement, and why the date on the paperwork is not the end of it). Banked and checked both ways Dec 20, `--terms 'protection period|safety clause'` zero; seller track, **no figure, no percentage, no claim about any particular agreement**.
| s1 | story | buyer_education | `explainer`: **the preliminary title report** — the document that arrives early in escrow listing what is recorded against the property (easements, liens, CC&Rs, mortgages), and that its **exceptions** section is the part worth reading, because those are the things title insurance will *not* cover. **The day's education piece and the day's client-facing row: keep its own `BUYER` keyword and add `cta_sub: tidycal.com/memorialdinh/15-minute-call`** — Thu Dec 24 is Christmas Eve, so the weekly offer moves here. **No fee figure, no company named, no claim about any particular property.** `subhead`: "General information, not legal advice. Read your own report." No fetch. |

### Wed Dec 23 — agents and move-up sellers.

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | agent_attraction | `spotlight` **#14: how Memo debriefs a listing appointment with a newer agent afterwards** — what gets reviewed, what the agent writes down, and what changes before the next one. **Memo's own cadence only; name no Epique program, perk, benefit, tool or figure.** **No income language, no "you'll earn", "subject to plan terms" on anything plan-related, never run down another brokerage.** The Wednesday Spotlight, carried over from last week's bench where it was checked. CTA `MATH`. Send line: "Send this to the agent who has their first listing appointment this month." Log to `spotlight-log.csv`. |
| s1 | story | seller_education | `explainer`: **an escrow holdback** — when a repair can't be finished before closing, a sum is held from the seller's proceeds and released once the work is done and verified, on terms written into the escrow instructions. **The day's education piece and the week's only move-up-seller row — it must not be cut.** **No dollar figure, no percentage, no timeline, and no claim that any lender or escrow company will agree to one.** `subhead`: "General information, not legal advice. Terms are negotiated." CTA `SELLER`. No fetch. Checked both ways Dec 20: `bot.seen` clean, `--terms 'holdback|hold back'` zero. |

### Thu Dec 24 — Christmas Eve. **The `process` requirement lands here; `s1` carries the week's one `quote`.**

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | buyer_education | `process`: **what the title company actually does between an accepted offer and closing day** — the search, the preliminary report, clearing the exceptions, the payoff demands, then recording. **Restores the daily `process` requirement, the one Memo asked for on Oct 28 that has had no home since Dec 4.** Serves buyers and sellers both. Definitional and ordered, **no figure, no fee, no company named, no timeline promised.** Lifted from last week's bench, where it was checked; re-checked Dec 20 (`--terms 'title company|escrow officer'` zero). CTA `BUYER`. Send line: "Save this for the week after your offer is accepted" — a save prompt is the right second-best here (HOOK RULE 9). No fetch. |
| s1 | story | motivation | `quote` — **the week's one, now that reels are back** (§7 rule 5 reverts from two to one). The clarity register: **"Clarity is not a feeling. It is a number you can repeat out loud."** **No hype, no "manifest", no "grind", no urgency, no deadline, no promise about anyone's outcome.** Deliberately different from Dec 17's *"a decision you can explain is one you can live with"* (that one is about explaining a choice; this one is about having the number first) and from Dec 10's readiness line. `subhead` keeps it to one plain line. No fetch. |

### Fri Dec 25 — Christmas Day. Keep it short and human.

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | buyer_education | `myth`: **a home inspection is not pass/fail.** It is a report on condition, not a verdict — no one issues a passing grade, the inspector does not price repairs, and what the buyer does with the findings is a negotiation, not an outcome the report decides. **Adjacent but distinct from Oct 26's 48-page-report post, which was about the report's length — the hook must not be about page count.** `--terms 'pass or fail'` returned zero. **No figure, no cost, no inspector or company named, no claim about what any inspection will find.** CTA `BUYER`. Send line: "Send this to whoever has an inspection on the calendar." No fetch. |
| s1 | story | community | `explainer`: **a mortgage recast** — paying a lump sum against principal and asking the servicer to re-amortise the remaining balance over the remaining term, which lowers the payment without changing the rate and without refinancing. **The sphere / past-client row — it must not be cut**, and the right question for the week a year-end bonus lands. **Not every loan or servicer allows it and there is usually a fee; say both.** **No fee figure, no servicer named, no claim about anyone's loan.** `subhead`: "General information, not lending advice. Ask your servicer." CTA `BUYER`. No fetch. Checked both ways Dec 20: `--terms 'recast'` zero. |

### Sat Dec 26 — humor returns, and the investor row. **The fresh-rate piece yields — see below.**

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | humor | `meme`: **the lender who needs one more document the week of closing, and then one more after that.** **Already written and rendered at `queue/2026-12-05/r2.yaml` and never published — reuse it rather than rewriting.** First humor slot since Dec 4; `insights.json` has `track:humor` at the best save rate of any track the bot writes (0.05%). Memo is the one gently roasted, the joke is about the process, **and Fair Housing applies to it exactly as to a listing.** No fake stat as a punchline. |
| s1 | story | investment | `explainer`: **a lender's rent schedule (Form 1007)** — the appraiser's opinion of market rent for the subject property, which is what an underwriter uses when rental income is counted toward qualifying, not the rent the seller says they collect. **The week's only investor row.** Banked and checked by Mentor on Dec 13, re-checked both ways Dec 20 (`--terms 'rent schedule\|1007'` zero). **No figure, no percentage, no claim about what any lender will count.** `subhead`: "General information, not lending advice." CTA `INVEST`. No fetch. |

**The fresh-rate row yields this week, named here per §7 rule 9.** Dec 19 `r1` already ran the newest
PMMS print (7.15%, as of Dec 17, 2026) as a `stat` reel and Dec 21 `r1` ran a second `stat` reel on the
C.A.R. November report. A third rate row inside eight days is the same row again, and Saturday's queue
is written **Christmas Eve night**, when a holiday-week print may not have advanced at all. **Scribe:
do not rerun the PMMS number this week.** It comes back Sat Jan 2.

### Sun Dec 27 — agents and the inheritor row.

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | agent_attraction | `spotlight` **#15: how Memo coaches a newer agent through a first price-reduction conversation with a seller** — what gets prepared before the call, what the agent says first, and what the seller is actually being asked to decide. **Memo's own practice only; name no Epique program, perk, benefit, tool or figure.** Same guardrails as #14: **no income language, "subject to plan terms" on anything plan-related, never run down another brokerage, and never imply a price cut is what any particular home needs.** Checked both ways Dec 20 (`--terms 'price reduction\|reduce the price'` zero). CTA `MATH`. Send line: "Send this to the agent dreading that call." Log to `spotlight-log.csv`. |
| s1 | story | community | `explainer` ⚠: **the California revocable transfer on death deed** — a recorded deed that passes a home to a named beneficiary on death without probate, that the owner can revoke at any time while alive, and that does nothing about a loan or a lien on the property. **The week's inheritor / trustee row — it must not be cut.** Gentle and procedural per §3, **not a pitch, and not advice on how anyone should hold title.** **One source, search first, never type the host** (California Courts self-help, or leginfo for Prob. Code §5600 et seq.). **No fee figure, no form number stated without the page, no timeline, no claim about what a court will do.** `subhead`: "General information, not legal advice. Ask your own attorney." **No-fetch swap:** `explainer` on **what a "certificate of trust" is** — the short document a trustee gives escrow in place of the whole trust, proving authority without exposing the terms. Checked both ways Dec 20 and clean; `subhead`: "General information, not legal advice." CTA `SELLER` either way. |

---

## The carousel bench — checked fresh, for the Canva task and for Memo

**Not Scribe's rows.** `c1` and `c2` come from the Canva carousel task. These are checked and ready so
a day never gets planned blind, in rough priority order:

| # | kind | track | angle |
|---|---|---|---|
| c2 | post | laws_and_updates | **🔴 The Jan 1, 2027 effective-date roundup — Memo's Nov 27 ask, eight weeks unwritten.** Which California chaptered bills take effect Jan 1, 2027, what each changes, who it affects, and what to do now; plus any bill that has passed one house and is **not law yet**, with its exact status in plain words. **Every bill number and status from `leginfo.legislature.ca.gov` the same day, search-first. Never call a pending bill a law and never predict whether it passes.** This should open the week of Dec 28. |
| c1 | post | local_spotlight | **Origin-story carousel, one city, never twice** (HOOK RULE 4). Unused and nearest to his service areas: **Lomita, Hermosa Beach, Manhattan Beach, Norwalk, Downey, Bellflower, Paramount, La Palma, Hawaiian Gardens.** Every fact from the city's own site, read that day. **Places and history only, never who lives there.** |
| c1 | post | buyer_education | **The California automatic homestead exemption and what it protects.** Banked. **One source** — CA Courts or leginfo, search first — and **do not state the amount without the page.** Keep it to what it protects, not what anyone should do. |
| c1 | post | buyer_education | **What a "cloud on title" is and how it surfaces before closing.** Banked Dec 13; `bot.seen` scored 60% against the unrelated Nov 21 Closing Disclosure post and `--terms 'cloud on title\|title defect'` returned zero — **judged fresh by hand.** ⚠ Note it now overlaps **Tue `s1`** (the preliminary title report) — run it only if a fortnight has passed. |
| c1 | post | local_spotlight | **What a probate referee is and does in a California probate sale.** `bot.seen` scored it 50% against four unrelated captions (the 3⅓% withholding post, the termite quiz, a sales-pace post) and **`--terms 'probate referee'` returned zero** — a textbook dilution false positive (§6). **Judged fresh by hand and banked, not planned.** Needs one official source. |

---

## Audience balance across the week (playbook §3 and §7 rule 2)

Twelve rows: six reels and six stories.

| Audience | Rows |
|---|---|
| First-time buyers | Tue `r1`, Tue `s1`, Thu `r1`, Fri `r1` — **4** |
| Move-up sellers | Wed `s1` — **1**, and it may not be cut |
| Investors | Sat `s1` — **1** |
| Inheritors / trustees | Sun `s1` — **1**, and it may not be cut |
| **Agents** | Wed `r1`, Sun `r1` — **2**, back from **zero** after three weeks |
| Sphere / past clients | Fri `s1` — **1**, and it may not be cut |
| Motivation (serves everyone) | Thu `s1` — **1** |

**Agents go from zero to two** — the Spotlight series restarted Dec 20 at #13 after freezing at #12 on
Dec 2, and the reel slot is what made it possible. **Sellers drop from two to one** to pay for it;
Thu `r1` serves them too even though it is tracked as buyer education. **No audience is at zero this
week, the first time since Dec 6.** Buyers at four is deliberate: they are the only audience the dropped
`quiz` template was serving daily, and **market-data rows are exhausted this week** — every city and
county cut in `ca_cities.json` has run inside 120 days (see Killed in checking), so there is no
`market_update` row to give them to.

## Directives applied, and which choice each one drove

| Directive (`data/insights.json`, updated Dec 20) | Where it lands |
|---|---|
| "The `stat` template gets shared most. Use it at least once today." | **Tue `r1`** — the FHA 203(k) Limited cap. First week since Nov 29 a `stat` is structurally possible on a Scribe row, because the reel slot came back. **It is not a market-data row on purpose**: every city and county cut in `ca_cities.json` has run inside 120 days. |
| "Local Spotlight gets saved the most. Write at least one piece built to be saved — a checklist, a number worth keeping, or a comparison." | `checklist` is dropped everywhere by the Dec 18 plan. Met instead with **Thu `r1`** (an ordered process worth saving, carrying an explicit save prompt) and **Sat `s1`** (a form name worth keeping). **The local-spotlight track itself rides `c1`**, where it is the best-performing track the bot touches, and the carousel bench carries an origin-story row. |
| "Write an extra Untagged piece and one fewer Birthday Club piece." | **The Untagged half is an artifact** — 241 of the scored rows are Memo's own camera, which the bot cannot write (playbook §6). The Birthday Club half is applied: **no Birthday Club row this week.** |
| "Stop using the `cta` template for now — it runs at 0.0%." | **No `cta` template anywhere.** The weekly 15-minute offer rides **Tue `s1`** as `cta_sub`. |
| Tip: "Best-performing look: graphite (2.7%). Weakest: slate (0.2%)." | **Not applied, deliberately.** `design.theme` is never set — the renderer's no-repeat rule is worth more than a theme reading on an account this reach-starved. |

## Banked and checked fresh — use these when a ⚠ item can't be sourced

Run through `bot.seen`, a `--terms` scan **and** a bare-subject-noun scan on Dec 20, 2026, all clean.
**No source needed unless marked.**

- **What a "certificate of trust" is** — the short document a trustee gives escrow in place of the
  whole trust. *(the Sun `s1` no-fetch swap)*
- ~~**A listing agreement's protection period**~~ — **STRUCK Dec 26, 2026 by Scribe: BURNED.**
  `queue/2026-11-15/r1.yaml` teaches it as item 4 of its caption, verbatim. The Dec 20 `--terms` scan
  returned zero because **`data/posts.csv` truncates every caption at 140 characters**, so neither
  `bot.seen` mode can see a topic taught in a post's body. Clear candidates by grepping the queue YAML
  too (`grep -rniE '<subject>' queue/ --include='*.yaml' -l`). See `knowledge/market-notes/2026-12-28.md`;
  **Mentor: the other four banked rows were cleared by that same scan and need re-checking.**
- Whether you can tour a home listed "coming soon" before it goes active.
- The letter that arrives after closing offering to sell you a certified copy of your grant deed for a
  fee, and what the county recorder actually does. *(**never state a fee amount**)*

**Needs one source — and search first, never a typed URL:**
- The California automatic homestead exemption and what it protects. *(also on the carousel bench)*
- What a probate referee is and does in a California probate sale.

**Killed in checking this week — do not re-plan these:**
- **Prorations at closing.** Nov 27 `r1` ran *"A property tax bill covers a stretch of time, not a
  moment. So when a house changes hands…"* — that **is** the proration teaching, 23 days ago.
  `--terms 'prorat'` returned **zero**, because the caption never uses the word. **Burned — and the
  reason §7 rule 1 now says to scan the mechanic in plain words, not only the term of art.**
- **Who pays the buyer's agent / the buyer representation agreement.** Nov 5 ran a quiz on exactly
  that. **Burned.**
- **City-by-city active listings year over year.** Nov 13 ran *"Active listings, September 2026 against
  September 2025: Cypress up…"* across the same cities. A November version is the same row with a new
  number, six weeks later. **Burned** — and it is why Tue `r1` is the rent-measure gap instead.
- **"A cash offer always wins."** Nov 7 ran cash-offer-or-list and Nov 29 ran *"the highest offer isn't
  always the best offer."* **Burned.**
- **Asking rent against the Census median rent.** Nov 12 ran *"In September 2026, typical asking rent
  across the cities I work…"* and Nov 11 ran Long Beach and Lakewood rent growth. `--plan`'s compound
  flag caught `asking-rent` against Nov 12 and **it was right.** This was on the bench since Dec 13 —
  **struck.**
- **The typical year a home was built, by city.** Nov 17 ran *"The typical home in Lakewood was built
  in 1957."* `bot.seen` scored it 31%; the bare-term scan `built in 19` found it instantly. **Burned.**
- **Riverside and San Bernardino County medians year over year.** Nov 4 ran *"Two counties that share
  a border. One year. Opposite directions."* **Burned.**
- **The Loan Estimate form.** Nov 25 ran *"Two lenders, two quotes… get your Loan Estimates the same
  day"* and Nov 30 ran the three-day CFPB window. **Burned.**

## Spotlight subjects — #13 published Dec 20, #14 and #15 planned

The series restarted Dec 20 after freezing at #12 on Dec 2. **#14 is Wed Dec 23, #15 is Sun Dec 27.**

**Burned, do not repeat within 30 days:** the AI toolkit, the brokerage comparison calculator, the
RevShare calculator, the team calculator, lead and marketing programs and the technology fee, stock
awards / Double Stock Award / Power Award / declining caps / 401(k), Power Coaching and Forever
Mentorship, CliqueOffers, Power Academy, transaction and compliance support, Power Summit, the cap and
fees after cap, agent benefits and health insurance, the first 30 days with Memo's team (#9), Power
Wednesday (#10), Arbres and the tree-per-sale programme, the four questions worth asking any brokerage
(#11), the weekly accountability check-in (#12), and **what Memo does when a deal falls apart (#13,
Dec 20)**.

**Left unused:** local meetups and culture; how Memo decides which new lead an agent calls back first
(checked clean Dec 20, banked for #16); and **the Epique Asian Network** — which is real and fresh, and
is **held back again on purpose.** It needs an official Epique page read the same day, it must describe
a professional network for agents and say **nothing about anyone's national origin**, and it must never
imply what languages Memo speaks. With a Fair Housing defect still live from Nov 24, this is still not
the week to write the one Spotlight whose subject touches a protected class. **Keep it benched until
Memo says otherwise.**

## Burned — already covered, do not plan

On top of the list in CONTENT_BRIEF: price per square foot, "is the price negotiable", "price vs terms
vs timing on an offer", "should I wait until spring", HOA dues, rate locks, how co-buyers hold title,
what a quitclaim deed does, price bands and search filters, escrow week by week, the seller net sheet,
earnest money, discount points, the Homeowners' Exemption, special assessments, the sell-first myth,
the five numbers before a rental offer, 30-year vs 15-year, the Nov 1 property tax installment **and
the Dec 10 delinquency date**, what a seller sees when an offer lands, the November calendar, owner's
vs lender's title insurance, days on market and what resets it, median days on market across Long
Beach's ZIPs, median days on market by SoCal county, escalation clause vs a higher offer, the appraisal
coming in under the purchase price, the seller credit vs price reduction, contingent vs pending, months
of supply by SoCal county, the Long Beach two-year ZHVI move, the Long Beach price-cut share as a
single-city row, the eight-city price-cut share, the median price per square foot, what a lender
verifies, cap rate vs cash-on-cash, what happens if the buyer backs out after contingencies are
removed, the seller rent-back after closing, the Transfer Disclosure Statement line-by-line read,
"as-is" and the duty to disclose, mortgage insurance and the 20-percent myth, owned vs leased solar,
online estimates vs closed sales, the first 72 hours after acceptance, the Closing Disclosure read, the
five things not to do between acceptance and keys, who pays for the termite report, the appraisal
contingency, **prorations at closing, the buyer representation agreement, city-by-city active listings
year over year, the cash-offer myth and the Loan Estimate form** — and everything in
`queue/2026-11-02/` through `queue/2026-12-22/`, which now also includes the year-end house file,
Spotlight #12 and #13, the January listing order of operations, the DSCR loan, rate shopping and credit
inquiries, the December clarity quote, the supplemental property tax bill, close of escrow vs
recording, the Dec 3 / Dec 10 / Dec 17 PMMS prints, the one-more-document meme (**written, skipped,
unpublished — still reusable, and it runs Sat Dec 26**), partition actions among heirs, who to call
first when a house is inherited, the 1031 clocks, the VA funding fee, the LA County documentary
transfer tax, home acquisition debt and the mortgage interest deduction, the pre-1978 lead disclosure,
the escrow-account analysis in January, the gift of equity, occupancy on a duplex loan, the notice to
perform, the step-up in basis, the inherited loan and successor in interest, the pre-rain walk-around,
defensible space, the flood-zone check, earthquake insurance and the CEA, Form 1099-S, the CFPB
servicing rule, the IRS under-15-day rental rule, repairs vs improvements on a rental, seller
concession caps by loan type, the escrow/impound account, the successor trustee, the median sale price,
the $1M-plus share of California sales, the Jan 1 lien date, "back on market", the home protection
contract, the HOA reserve study, the estate-sale company, the holiday travel walk-around, and the
city-rules carousels for Redondo Beach, El Segundo, Cypress, Cerritos, Agoura Hills, Aliso Viejo,
Alhambra, Anaheim, Arcadia, Brea, Artesia, Buena Park, Avalon and Costa Mesa.
