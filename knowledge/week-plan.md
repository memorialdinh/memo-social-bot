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
Four of its bullets predate the Nov 25 volume change, the Nov 26 three-carousel cadence and the
**Nov 27 stop list**. What Scribe actually does now:

| The old bullet says | What Scribe actually does now |
|---|---|
| "One `humor` meme most days." | **One humor slot a week, Saturday, in a REEL slot.** `meme` is on the stop list's *preferred* reel list, so it is also the safest thing in the week. |
| "Stories s1–s3 tease p1–p3. s4 teases a reel. s5 rotates…" | **Two stories. `s1` is a `quiz` teaser for a reel or a carousel; `s2` carries the education piece.** There is no s3–s5. Stop list: stories may only be `quiz`, `tip`, `quote` or `explainer` (and `explainer` only with a DM keyword CTA). |
| "Thursday's market piece uses that morning's fresh Freddie Mac PMMS release." | **The fresh-rate piece is SATURDAY.** Scribe writes two days ahead, so Thursday's queue is written Tuesday night — before the print exists. Saturday's queue is written Thursday night, after it. |
| "directives override the kind mix (e.g. 3 reels instead of 2)" | **The day's shape is fixed by the carousel cadence**: `c1`/`c2`/`c3` from the Canva task at 07:05 / 12:05 / 17:05, then `r1`, `r2`, `s1`, `s2` from Scribe. Directives govern template and track *inside* that, never the count. |

Also standing: **`quote` is one a week and rides a story** (this week **Thu Dec 3 `s2`**), and the
**weekly 15-minute-call offer rides an existing piece as `cta_sub`** — never a `cta` card.

---

## Week of Tuesday, December 1 – Sunday, December 6, 2026

Written by Mentor on Sunday Nov 29, 2026 (the 4:36pm PT run). Every `r` angle below was run through
`python -m bot.seen` before it went in the file, and `--plan` was run clean after.

**Why Tue–Sun.** Scribe's 7:47pm PT run writes the queue for **two days later**, so tonight's run
writes **Tue Dec 1** and Friday's writes **Sun Dec 6**. `queue/2026-11-30/` is already written and
complete — **do not touch it.**

**The day is 5 feed items + 2 stories, and Scribe writes four of them.** `c1` (07:05), `c2` (12:05)
and `c3` (17:05) come from the "Canva carousel" task; Scribe writes **`r1`, `r2`, `s1`, `s2`** and
**no `p1`, `p2` or `r3`**. The three-a-day carousel cadence has now run four days straight
(Nov 26 → Dec 1), so treat it as the norm. **If a day's carousels are missing**, fall back to the
brief's clause — `p2` at 07:05 for a missing `c1`, `r3` at 12:05 for a missing `c2`, `p1` for a
missing `c3` — and say so in the report.

**Read the day's `c1`–`c3` before writing the reels.** The carousels are Memo's and they now carry
the city-by-city, law and `coming_soon` tracks. **Dec 1's three are the VA funding fee, the Prop 19
55-and-over base-year transfer, and the K Line extension to Torrance** — so nothing on Dec 1 touches
VA loans, Prop 19 or transit and development. Later days' carousels are not known yet: check them.

### What the numbers said this week, and what it changed

- **🔴 One live Fair Housing defect, and it is the week's best-performing post.** `queue/2026-11-24/c1`
  — the Long Beach carousel — is still up on Instagram, Facebook and LinkedIn. Its caption reads
  *"Long Beach has a neighborhood for every lifestyle, and I'll help you find yours… let's talk about
  where you'd fit,"* and the LinkedIn version says Belmont Shore, Retro Row and Bixby Knolls *"each
  attract a different buyer for different reasons."* Matching people to neighbourhoods by lifestyle
  or fit is **steering language** — §5's "describe places, never who should live in them" exists for
  exactly this. It did **133 reach and 6 engagements**, the best bot item of the week, so it is the
  one getting seen. **Only Memo can edit or delete it.** The same day's CTA, *"DM me 'LONG BEACH'"*,
  is also not a keyword the engagement bot answers — those DMs went nowhere.
- **The carousels are no longer a thin finding — they are the finding.** Nov 23–29 on Instagram:
  **10 carousel rows took 10 of the bot's 16 engagements on 393 reach**, and lifetime
  `template:carousel` now reads **n=24, 1.24% rate, 0.7 engagements per item** — the highest
  engagements-per-item of any template by more than double (next is `compare` at 0.3). Nothing the
  renderer produces comes close. The feed belongs to the carousels and the plan below assumes it.
- **Local beats everything else the bot writes.** The top item was a `local_spotlight` carousel about
  Long Beach places — 133 reach against a 25-reach median for the week's other feed items — and
  `track:local_spotlight` has the highest engagements-per-item of any track in `insights.json`
  (0.9, n=7). **n=7 is thin and this is not yet a finding**, but it points the same way as the
  Redondo Beach carousel Memo queued for today, which reads clean: it names the Pier, King Harbor,
  the Esplanade and the Strand and says nothing about who lives there. **That is the shape to copy —
  places, not people.** The Nov 24 defect is what the same idea looks like done wrong.
- **Stories earned nothing at all. Fourteen rows, 438 reach, zero engagements, zero saves, zero
  shares.** That is the whole week. The stop list already cut five story templates on Oct 20 – Nov 26
  data; this week says the remaining four are not earning either. **Do not spend a requirement on a
  story expecting it to convert** — a story is where a requirement goes to survive, not to work.
- **His own camera content is still out-earning the bot, fifth week running, but the gap narrowed.**
  Instagram Nov 23–29: his **18 untagged rows took 89 engagements on 1,375 reach (6.47%)**; the bot's
  **38 tagged rows took 16 on 1,254 reach (1.28%)**. That is 5:1, against 10:1 last week — the bot's
  engagements went 9 → 16, all of the increase from carousels. **The fitness journey, showing days,
  escrow wins, family. The bot cannot make this.** It is still the ceiling.
- **🟢 A clean publishing week. Nothing was missed.** Every item Nov 23–29 reads `posted` on every
  platform. **The Nov 19 7–10pm miss has not recurred and the slot is gone** — the carousels carry
  explicit times and the only auto-timed feed items left are reels. `post_hours` still starts at 19,
  so a fallback `p1` written for a missing `c3` would land there again; that is the one way back in.
- **⚠ But `c3` publishes about 70 minutes late, every day.** Nov 27 and Nov 28 both: scheduled 17:05,
  posted **18:15–18:16**, while `c1` (07:05 → 07:15) and `c2` (12:05 → 12:16) are on time to the
  minute. The publisher has no run in the 17:00 hour. `best_times.json` puts Instagram hour 17 at
  **1.10–1.12×** and hour 18 at **0.78–0.86×**, so the slip moves the day's third carousel out of a
  strong hour into a weak one. **Config is Memo's**, so the plan cannot fix it — **tell him.**
- **The directive `stat` is planned in the table every day it fits, and all five are no-fetch.**
  `data/market/ca_cities.json` (regenerated Nov 22) carries Realtor.com through **October 2026**,
  Zillow ZHVI/ZORI through **Oct 31 2026**, ACS 2020–2024 and the C.A.R. October county table.
  Carry the period on the graphic every time. **Never build a row on the owner/renter split** —
  tenure edges toward who lives where, and §5 wins. `redfin` is `null` for every service city, so
  there is still no sale-to-list figure.
- **🟢 The fetch wall is per-site, not global.** `irs.gov`, `consumerfinance.gov` and
  `freddiemac.com/pmms` all returned HTTP 200 on Nov 28. `fhfa.gov`, `dre.ca.gov` and the leginfo
  code TOC did not. Try the ⚠ fetch; it may well work now.
- **⚠⚠ FHFA 2027 conforming loan limits: announced, blocked on the fourteenth run, published zero
  times.** It is the one number that changes what a buyer can borrow without a jumbo loan, the
  *explainer* is already burned so the news is the number, and by mid-December every lender's
  newsletter will have carried it. **If `fhfa.gov` loads on any run this week, it is real news: it
  takes that day's `r2` `stat` slot, the planned no-fetch stat moves to the banked list, and nothing
  else on the day changes.** Cite FHFA's own release only. **A lender's pre-announced figure is not
  the conforming limit.**
- **`knowledge/faq-topics.md` is still empty** — seven runs have now flagged it. The brief's "turn a
  follower question into a piece each day" cannot be met and Scribe will not invent a follower.

### One fetch a day, marked ⚠ — and four of the six days need none

- **Thu Dec 3 — the rate-shopping window.** `consumerfinance.gov`, read the same day (it loaded
  Nov 28). No-fetch fallback named in the row.
- **Fri Dec 4 — the supplemental property tax bill.** LA County Assessor or Treasurer-Tax Collector,
  read the same day. Blocked on Nov 25 and still unwritten; well-timed against the Dec 10 first-
  installment delinquency and the Feb 1 second. No-fetch fallback named in the row.
- **Sat Dec 5 — the newest Freddie Mac PMMS print.** `www.freddiemac.com/pmms` **first** this week —
  it loaded Nov 28 — then `freddiemac.gcs-web.com/news-releases`, then `globenewswire.com`. Next
  print due **Thu Dec 3**. **If it has not advanced past 7.21% (as of Nov 25, 2026), do not rerun
  it** — take the named no-fetch swap.
- **Tue, Wed and Sun need no fetch at all.** Both Spotlights are Memo-own-cadence subjects by design,
  so the series cannot stall on a walled run again.

### Where the day's requirements collide, Mentor names the row that yields

Four daily requirements (`process`, education, questionnaire, directive `stat`) and two reels, because
the stop list bars `process` and `stat` from a story and bars `checklist`, `explainer` and `compare`
from a reel. So **the questionnaire rides `s1` as a `quiz` every day** — it is the only one of the
four with a legal home outside the feed — and the education piece rides `s2` unless a reel is free.
**The Wed/Sun Spotlight never yields, and neither does Saturday's humor reel.** On those three days
the row that yields is named in the day heading.

---

### Tue Dec 1 — first-time buyers, and the week's one sphere piece. **Nothing yields.**

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | market_update | `stat`: how many listings have already cut their price — **Redondo Beach 44.4% and Cypress 44.4%, Lakewood 39.3%, Torrance 33.1%, Long Beach 31.4%, Cerritos 28.6%**. Realtor.com **October 2026** via `ca_cities.json`, **no fetch**. "Realtor.com, Oct 2026" on the graphic. The point is that a cut asking price is ordinary right now, not a signal about any one house. **State what happened; never where it goes next.** **The day's directive `stat`.** |
| r2 | reel | buyer_education | `process`: the final walkthrough — what it is actually for, what to check in the last days before closing, and what to do if something is wrong. **The day's `process`.** Definitional, no figure, no fetch. **Do not state a contractual remedy or a deadline** — describe the sequence and say to call your agent. |
| s1 | story | buyer_education | `quiz` teaser for `r2`, answered by DM. **The story questionnaire.** |
| s2 | story | community | `tip`: the year-end house file — the closing statement, the property tax receipts and the receipts for anything you improved, and why a homeowner keeps all three. **The day's education piece** and **the week's sphere/past-client row — it must not be cut.** Seasonal, no figure, no fetch. **"General information, not tax advice. Ask your own CPA." in `subhead`.** |

### Wed Dec 2 — Spotlight day. **The directive `stat` yields.**

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | agent_attraction | `spotlight` **#12: what a weekly accountability check-in with Memo actually looks like** for an agent on his team — the cadence, what gets reviewed, what he does when the numbers are flat. **Describe only Memo's own cadence and name no Epique program, perk, benefit or figure** — that is what makes this writable with the fetch wall fully up, the shape that worked for #9 and #11. **No income language, no "you'll earn", "subject to plan terms" on anything plan-related, never run down another brokerage.** Speaks to **all licensed agents, wherever licensed** — not "SoCal agents". CTA `MATH`. Log to `spotlight-log.csv`. **Never the row that yields.** |
| r2 | reel | seller_education | `process`: the order of operations for being on the market in January — what gets priced, inspected, repaired and photographed, and in what order, so the listing is live when the new-year buyers start looking. **The day's `process`** and the seasonality row (§4, the January listing wave). **Not "should I wait until spring" — that is burned.** **Say nothing about what January's market will do.** No figure, no fetch. |
| s1 | story | seller_education | `quiz` teaser for `r2`, answered by DM. **The story questionnaire.** |
| s2 | story | investment | `explainer` **with a DM keyword CTA** (the stop list allows a story `explainer` only with one): what a DSCR loan is — the lender underwrites the property's own income instead of the borrower's. **The day's education piece** and the first investor row of the week. **No rate, no ratio, no figure of any kind** — the definition works without one, and an unsourced number on a graphic is what §5 forbids. **"General information, not lending advice. Not a loan offer." in `subhead`.** No fetch. |

### Thu Dec 3 — the weekly 15-minute-call offer. **The `process` yields.**

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | buyer_education | `tip` ⚠: rate shopping — why several mortgage quotes gathered close together are treated differently from opening several new accounts, and what to do before you start. **The day's one fetch: a `consumerfinance.gov` page read the same day** (it loaded Nov 28). **State no day count, no score figure and no scoring-model name unless the page loads** — describe the behaviour and send people to their lender. **The day's education piece, and the day's client-facing feed piece: keep its own `RATES` keyword and add `cta_sub: tidycal.com/memorialdinh/15-minute-call`.** It rides a reel, not a post, because reels have not been missed. *No-fetch fallback:* `tip` on what an escrow holdback is and when money stays in escrow after closing — **the offer rides `r1` whichever topic it carries.** |
| r2 | reel | market_update | `stat`: active listings against a year earlier — **Cypress +47.9%, Lakewood +32.2%, Long Beach +22.3%, Torrance +16.3%, and Redondo Beach the one that went the other way at −7.0%**. Realtor.com **October 2026** via `ca_cities.json`, **no fetch**. Period on the graphic. The point is that inventory did not move the same way in neighbouring cities. **Describe what happened; no forecast.** **The day's directive `stat`.** **If `fhfa.gov` loads this run, the 2027 conforming limit takes this slot instead and this row moves to the bench.** |
| s1 | story | buyer_education | `quiz` teaser for `r1`, answered by DM. **The story questionnaire.** |
| s2 | story | motivation | `quote` template. **The week's one and only `quote`.** The clarity register, December: you do not need to feel ready, you need to know your number — and finding the number out is a conversation, not a commitment. **No hype, no "manifest", no "grind", no hustle-porn, no promise about anyone's outcome.** |

### Fri Dec 4 — property tax runway. **Nothing yields.**

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | seller_education | `process` ⚠: the supplemental property tax bill — why it arrives after you buy, roughly when, and what to do with it. **The day's one fetch: an LA County Assessor or Treasurer-Tax Collector page read the same day.** Blocked on Nov 25 and still unwritten; seasonality puts it right between the Dec 10 first-installment delinquency and the Feb 1 second (§4). **State no dollar figure, no rate, no penalty percentage and no date unless the page loads** — describe the sequence and send people to their own CPA and their county. **"General information, not tax advice." in `subhead`.** **The day's `process`.** *No-fetch fallback:* `process` on how a purchase triggers a reassessment and why your first tax bill is not the seller's — definitional, no figure, no date. |
| r2 | reel | market_update | `stat`: ten months of 2026, and typical values barely moved — **Cerritos +2.4%, Cypress +2.1%, Lakewood +0.8%, Torrance +0.4%, Gardena +0.1%**, Jan 31 to Oct 31 2026. Zillow ZHVI via `ca_cities.json`, **no fetch**. **Both the start and end dates on the graphic**; describe ZHVI as a smoothed index of typical values and "estimates, not an appraisal". **A flat ten months is what happened — say nothing about what the next ten do.** **The day's directive `stat`.** |
| s1 | story | seller_education | `quiz` teaser for `r1`, answered by DM, with the "not tax advice" line in **`subhead`**. **The story questionnaire.** |
| s2 | story | buyer_education | `explainer` **with a DM keyword CTA**: what "close of escrow" and "recording" actually mean, and why they are not always the same moment. **The day's education piece.** Definitional, no figure, no fetch. |

### Sat Dec 5 — rate day and the humor reel. **The `process` yields.**

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | market_update | `stat` ⚠: the Freddie Mac 30-year fixed weekly average from the **newest** print, and what the week-over-week move does to the payment on **one labelled example loan**. **⚠ the day's one fetch — `www.freddiemac.com/pmms` first** (it loaded Nov 28), then `freddiemac.gcs-web.com/news-releases`, then `globenewswire.com`. Next print due **Thu Dec 3**; put the as-of date the release itself carries in the `stat_label` and **never state a release day**. The PMMS scope sentence belongs on the piece (conventional, conforming, fully amortizing purchase loans, 20% down, excellent credit). State what happened; **never where it goes next.** The payment example states its assumptions and is **"not a loan offer"**. **If the print has not advanced past 7.21% (as of Nov 25, 2026), do not rerun it** — swap in the no-fetch `stat` on how many homes came newly on the market in October 2026 across the service cities (Long Beach 236, Torrance 88, Redondo Beach 60, Lakewood 40, Cerritos 36, Gardena 32, Cypress 24, El Segundo 4 — Realtor.com, Oct 2026, period on the graphic). **The day's directive `stat`.** |
| r2 | reel | humor | `meme`: the lender who needs one more document, the week of closing, and then one more after that. **The week's one humor slot, and it does not yield.** `meme` is on the stop list's preferred reel list. **Memo is the one gently roasted** — he is the person forwarding the request, not the villain — the joke is about the process, and **Fair Housing applies to it exactly as to a listing**: nothing about who lives where, who can afford what, or anyone's circumstances. No fake stat as a punchline. |
| s1 | story | market_update | `quiz` teaser for `r1`: which way the weekly average moved. **The story questionnaire.** **No bare figure without its as-of date on the graphic** — stories carry no caption, so the date has nowhere else to live. |
| s2 | story | community | `explainer` **with a DM keyword CTA**: when several heirs inherit one house and cannot agree what to do with it, what a partition action is — in general terms, and why the first call is a lawyer, not a listing. **The day's education piece** and the **inheritor/trustee row — it must not be cut** (playbook §7 rule 2 wants two, and this is the first). Gentle and procedural per §3. **"General information, not legal advice. Ask your own attorney." in `subhead`.** **No statute cite, no timeline, no cost figure, no claim about what a court would do.** No fetch. |

### Sun Dec 6 — Spotlight day, no fetch anywhere. **The directive `stat` yields.**

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | agent_attraction | `spotlight` **#13: what Memo does when an agent on his team has a deal fall apart** — how he gets on the file, what he takes off the agent's plate, and what the agent is expected to do. **Describe only Memo's own practice and name no Epique program, perk, benefit, tool or figure.** No income language, no "you'll earn", **"subject to plan terms"** on anything plan-related, **never run down another brokerage.** Speaks to all licensed agents, wherever licensed. CTA `MATH`. Log to `spotlight-log.csv`. **Never the row that yields.** |
| r2 | reel | investment | `process`: how buying triggers a reassessment and why the tax bill you inherit at closing is not the one you keep — the sequence from recording to the corrected bill. **The day's `process`** and the second investor row of the week. **No rate, no dollar figure, no percentage and no date** — the sequence is the piece, and "it depends on your county and your purchase price" is the honest answer. **"General information, not tax advice. Check with your county and your own CPA." in `subhead`.** No fetch. **If Friday's `r1` fetch failed and took this topic as its fallback, swap this row to `process` on what the title company actually does between offer and closing** (banked, no source needed). |
| s1 | story | investment | `quiz` teaser for `r2`, answered by DM, with the "not tax advice" line in **`subhead`**. **The story questionnaire.** |
| s2 | story | community | `tip`: who to call first when a house passes to you after a death — the escrow or title company, the county assessor, and your own attorney, and what each one is actually for. **The day's education piece** and the **second inheritor/trustee row — it must not be cut.** Gentle and procedural, grief-aware, **not a pitch.** **"General information, not legal or tax advice. Ask your own attorney." in `subhead`.** **No statute cite, no deadline, no tax figure, no dollar threshold.** No fetch. |

---

## Audience balance across the week (playbook §3 and §7 rule 2)

| Audience | Rows |
|---|---|
| First-time buyers | Tue `r2` `s1`, Thu `r1` `s1`, Fri `s2` — **5** |
| Move-up sellers | Wed `r2` `s1`, Fri `r1` `s1` — **4** |
| Investors | Wed `s2`, Sun `r2` `s1` — **3** |
| Inheritors / trustees | Sat `s2`, Sun `s2` — **2**, and neither may be cut |
| Agents | Wed `r1` (#12), Sun `r1` (#13) — **2** |
| Sphere / past clients | Tue `s2` — **1**, plus whatever the carousels carry |
| Market (serves buyers and sellers both) | Tue `r1`, Thu `r2`, Fri `r2`, Sat `r1` `s1` — **5** |

**Sphere is the thin one at a single row**, and it is thin on purpose: the stop list leaves a story
only four templates, both story slots are spoken for by the questionnaire and the education piece
most days, and the Birthday Club is down a piece by directive. **If Memo wants the sphere served
properly, the carousels are where it fits** — the Nov 24 Long Beach and Nov 29 Redondo Beach pieces
are sphere content and they are the best-performing things the bot publishes.

## Directives applied, and which choice each one drove

| Directive (`data/insights.json`, updated Nov 29) | Where it lands |
|---|---|
| "The `stat` template gets shared most. Use it at least once today." | **A `stat` reel is planned on four of six days** — Tue `r1`, Thu `r2`, Fri `r2`, Sat `r1`. It yields on Wed and Sun because the Spotlight holds `r1` and the `process` holds `r2`; those are the two days named above. |
| "Write 3 reels and 2 posts today instead of 2 and 3." | **Cannot be met and is not a reason to go over.** On a carousel day the three posts are the carousels and Scribe writes exactly two reels. The directive is reading a format split the cadence no longer has. |
| "Stop using the `cta` template." | No `cta` template anywhere. The weekly offer rides **Thu `r1`** as `cta_sub`. |
| "Write at least one piece built to be saved — a checklist, a number worth keeping, or a comparison." | `checklist` is on the stop list for reels, feed posts and stories alike, so this is met with numbers worth keeping: Tue `r1`, Thu `r2` and Fri `r2` each carry a city-by-city figure with its period. |
| "Write an extra Untagged piece and one fewer Birthday Club piece." | **The Untagged half is an artifact** — 194 of the scored rows sit in `track:untagged` because they are Memo's own camera posts, which the bot cannot write (playbook §6). The Birthday Club half is applied: no Birthday Club story this week. |
| Tip: "Best-performing look: graphite. Weakest: aurum." | **Not applied, deliberately.** `design.theme` is never set — the renderer's no-repeat rule is worth more than a 38-post theme reading on an account this reach-starved. |

## Banked and checked fresh — use these when a ⚠ item can't be sourced

Run through `bot.seen` on Nov 29, 2026 and fresh.

**No source needed:**
- What the title company actually does between offer and closing. *(the Sun `r2` alternate)*
- How a purchase triggers a reassessment and why your first tax bill is not the seller's. *(the Fri `r1` fallback and the Sun `r2` topic — only one of the two can use it)*
- What an escrow holdback is and when money stays in escrow after closing. *(the Thu `r1` fallback)*
- What "close of escrow" and "recording" mean and why they are not the same moment. *(Fri `s2`)*
- How many homes came newly on the market in October 2026 across the service cities. *(the Sat rate-row swap; figures above)*
- Typical asking rent against the Census median rent for one city — two different measures of what renting costs. *(ZORI Oct 31 2026 against ACS 2020–2024; both periods on the graphic)*
- What a DSCR loan is, with no figure attached.
- What a lender's rent schedule (Form 1007) is on a small multifamily.

**Needs one source:**
- **The 2027 conforming loan limits, once FHFA loads.** *(FHFA's own release only. Fourteen runs blocked. When it lands it takes that day's `stat` reel.)*
- The mortgage interest deduction limit and what counts as acquisition debt. *(IRS Pub 936 — `irs.gov` loaded Nov 28, so this is now writable)*
- 1031 exchange: the 45-day and 180-day clocks. *(IRS — writable since Nov 28, but run `bot.seen` against the Nov 26 1031 carousel's own wording first)*
- The California automatic homestead exemption and what it protects. *(CA Courts or leginfo. **Do not state the amount without the page**, and keep it to what it protects, not who should do what.)*
- The 2027 California law changes and the bills that have passed one house but are not law. *(Memo's Nov 27 ask. **Still unwritable** — `dre.ca.gov` and the leginfo code TOC both failed Nov 28, and leginfo's bill search is a form this fetch tool cannot submit. It needs a submittable leginfo query or a C.A.R. legal-update page that names the bills, then the bill's own page read the same day.)*
- Prop 19's base-year transfer for homeowners 55 and older. **Being used by the Dec 1 `c2` carousel — strike it from this list after Dec 1.**

## Spotlight subjects — #12 and #13 this week, and what is left after

Series is at **#11** (the four questions worth asking any brokerage, Sun Nov 29). This week uses
**#12 the weekly accountability check-in** (Wed Dec 2) and **#13 when a deal falls apart** (Sun
Dec 6). **Both are Memo-own-cadence subjects that need no Epique fetch**, which is deliberate: the
series stalled on Nov 18 when no Epique page loaded, and three of the last five runs hit the wall.

**Burned, do not repeat within 30 days:** the AI toolkit, the brokerage comparison calculator, the
RevShare calculator, the team calculator, lead and marketing programs and the technology fee, stock
awards / Double Stock Award / Power Award / declining caps / 401(k), Power Coaching and Forever
Mentorship, CliqueOffers, Power Academy, transaction and compliance support, Power Summit, the cap
and fees after cap, agent benefits and health insurance, the first 30 days with Memo's team (#9),
**Power Wednesday (#10, Nov 25)**, **Arbres and the tree-per-sale programme (#10's subject)**, and
**the four questions worth asking any brokerage (#11, Nov 29)**.

**Left unused:** local meetups and culture, and **the Epique Asian Network** — which is real and
fresh, and is **being held back again this week on purpose.** It needs an official Epique page read
the same day, it must describe a professional network for agents and say **nothing about anyone's
national origin**, and it must never imply what languages Memo speaks. After the Nov 24 Fair Housing
defect this is not the week to write the one Spotlight whose subject touches a protected class.
**Keep it benched until Memo says otherwise.**

## Burned — already covered, do not plan

On top of the list in CONTENT_BRIEF: price per square foot, "is the price negotiable", "price vs
terms vs timing on an offer", "should I wait until spring", HOA dues, rate locks, how co-buyers hold
title, what a quitclaim deed does, price bands and search filters, escrow week by week, the seller
net sheet, earnest money, discount points, the Homeowners' Exemption, special assessments, the
sell-first myth, the five numbers before a rental offer, 30-year vs 15-year, the Nov 1 property tax
installment **and the Dec 10 delinquency date** (both ran in the Oct 31 calendar note — the
supplemental bill on Fri Dec 4 is a different bill, and **must not re-run the calendar dates as its
hook**), what a seller sees when an offer lands, the November calendar, owner's vs lender's title
insurance, days on market and what resets it, median days on market across Long Beach's ZIPs,
**median days on market by SoCal county** (`bot.seen` flags the four-county phrasing at 57% against
the Nov 7 months-of-supply quiz), escalation clause vs a higher offer, the appraisal coming in under
the purchase price, the seller credit vs price reduction, contingent vs pending, months of supply by
SoCal county, the Long Beach two-year ZHVI move, the Long Beach price-cut share **as a single-city
row** (the eight-city version on Tue Dec 1 is the fresh one), the median price per square foot, what
a lender verifies, cap rate vs cash-on-cash, what happens if the buyer backs out after contingencies
are removed, and everything in `queue/2026-11-02/` through `queue/2026-11-30/` — which now also
includes solar-panel verification, lining up homeowners insurance before closing, the asking-rent
year-over-year row, California down payment assistance, five things to line up before the holidays
end, estimating market rent on a first rental, comparing Loan Estimates, Arbres, what a reconveyance
is, the three family-room house questions, the four homeowner documents, the Thanksgiving gratitude
quote, property tax proration at closing, the large unsourced deposit, appraiser vs assessor, the
perfect-credit-score myth, keeping your home as a rental, buying a rental with tenants in place, the
first 72 hours after acceptance, living in your home while it is listed, the Nov 25 PMMS print at
7.21%, the holiday-seller meme, the HOA resale package, writing a winning offer, comparing multiple
offers, the Redondo Beach local spotlight, inheriting a house with siblings, the permit-history
search, Spotlight #11, the Lakewood ADU rules, the Lakewood city-rules piece, Lakewood Town Square,
the IRS $250K/$500K main-home exclusion, the Closing Disclosure three-day rule, the Long Beach
ACS-vs-ZHVI value row, and back-up offers.
