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
Most of its bullets predate the Nov 26 carousel cadence, the **Nov 27 stop list**, the
**Dec 18 growth plan** and the **Dec 24 meme rule**. What Scribe actually does now:

| The old bullet says | What Scribe actually does now |
|---|---|
| "One `humor` meme most days." | **Humor rides `m1`, which is pre-made.** Under the Dec 24 brief rule, a day with `m1.yaml` has `m1` as its third feed item and Scribe writes **no `r1`** that day. This week that is **Wed Dec 30** and **Sat Jan 2** — so humor is already covered twice and **no humor row is Scribe's this week.** |
| "Stories s1–s3 tease p1–p3. s4 teases a reel. s5 rotates…" | **One story, `s1`.** `s2`–`s5` do not exist (`paused_ids: [c3, r2, r3, s2]`). `quiz`, `tip` and `checklist` are dropped everywhere, so `s1` is a `quote` or an `explainer`, nothing else. |
| "Thursday's market piece uses that morning's fresh Freddie Mac PMMS release." | **The fresh-rate piece is normally Saturday** — but **Sat Jan 2 has `m1` and therefore no `r1` slot**, so this week it moves to **Mon Jan 4 `r1`**, the first queue written after a Dec 31 print. Reason given in the day heading. **Never state the release day.** |
| "directives override the kind mix (e.g. 3 reels instead of 2)" | **The day's shape is fixed by the Dec 18 growth plan**: `c1` 07:05 + `c2` 12:05 from the Canva task, then **`r1` and `s1`** from Scribe — and **no `r1` on an `m1` day**. Directives govern template and track *inside* that, never the count. |

Also standing: the **weekly 15-minute-call offer rides an existing piece as `cta_sub`** — never a `cta`
card. **It lands on Thu Dec 31 `r1`.** New Year's Eve was considered and kept: a 9am reel on Dec 31 is
the natural moment to ask for a January call, and the only other Thursday in range is Jan 7.

---

## Week of Tuesday, December 29, 2026 – Monday, January 4, 2027

Written by Mentor on Sunday Dec 27, 2026 (the 4:36pm PT run). **Stop list applied.** Every row below
was run through `python -m bot.seen`, a `--terms` keyword scan, a bare-subject-noun and plain-English
mechanic scan, **and — new this week — a grep of every `queue/*.yaml`**, which is the check that found
most of the kills. **Eleven candidates were killed in checking** and are recorded at the bottom.

**Why seven days, Tue–Mon.** Playbook §7 rule 10 says Tue–Sun, which is six days — and six days
orphaned **Dec 28**, for which Scribe had to take a bench row with no Mentor row at all. Scribe's
7:47pm PT run writes the queue for **two days later**, so the runs from tonight through Sat Jan 2 write
**Tue Dec 29 through Mon Jan 4**, and next Sunday's Mentor run (Jan 3) covers Jan 5 onward. Seven rows
of days, no orphan. **Playbook rule 10 is updated to say Tue–Mon.**

### The day is 2 carousels + 1 reel + 1 story — except on an `m1` day, when the reel disappears

`c1` and `c2` come from the Canva carousel task, which Mentor does not control. Where they are already
queued they are named in the day heading so the reel and the story don't collide; where they are not,
**Scribe must read that day's `c1`/`c2` on the night it writes** and take a bench row if a topic
repeats. Fallbacks: a missing `c1` → `p2` at 07:05, a missing `c2` → `p1` at 12:05. **Nothing replaces
`c3`.**

**The questionnaire is structurally impossible all week** — `quiz`, `tip` and `checklist` are all
dropped by the Dec 18 plan and they were the only questionnaire templates. Skipped, not forgotten;
said once here instead of seven times in the day headings. **`process` rides Thu Dec 31 `r1`. The
education piece rides `s1` every day.**

**Every row carries a send line (HOOK RULE 9) and one DM keyword.** Sends are still the account's
measured gap — and this week proved it: see below.

### What the numbers said this week, and what it changed

- **🟢 THE BIGGEST THING ON THE ACCOUNT THIS WEEK WAS A LISTING REEL, AND IT WAS MEMO'S OWN POST.**
  The Dec 22 09:59 Instagram reel (Winchester, 30720 Expedition Dr, $644,500 — 5 beds, 2,540 sq ft)
  took **511 views, 347 reach, 35 engagements and 14 shares.** `insights.json` lists it as the
  account's #2 post. **Those 14 shares are more sends than this whole account had recorded since
  Oct 20** (11, per the Dec 18 note), and they came from one post. The bot's own carousel of the same
  Winchester listing (Dec 16 `l1`) took 4 engagements on 69 reach. **Same house, same price, same
  week: his reel did 5x the reach and 9x the engagement of the bot's carousel.** Sends are the ranking
  signal Mosseri names and the gap HOOK RULE 9 was written for — **a real address, read out by Memo on
  camera, is the only thing on this account that has ever produced them at scale.**
- **🔴 THE FIRST REAL READING OF THE REEL SLOT IS IN, AND THE REELS ARE THE WEAKEST BOT FORMAT.** Memo
  asked on Dec 20 to measure the Dec 18 change on **reach per item and sends per reach**, not item
  counts. Dec 21–27, Instagram, bot rows only: **carousels 13 items / 642 reach / 7 engagements →
  49.4 reach per item**; **reels 6 items / 208 reach / 3 engagements → 34.7 reach per item**;
  **stories 7 items / 199 reach / 1 engagement → 28.4 reach per item.** **Sends per reach: 0.00% on
  all three — zero shares across all 26 bot rows.** Every reel carried the send line and every reel
  produced nothing. **One week is not a verdict and reach is the constraint, not the copy** — but the
  reel slot has not out-earned the carousel it replaced, and the honest reading is that **the format
  change did not move the account.** Next Sunday has two weeks of reel data.
- **His own camera is the ceiling, ninth week running.** IG Dec 21–27: his **16 untagged rows took 80
  engagements on 1,471 reach (5.44%) with 16 shares**; the bot's **26 rows took 11 on 1,049 (1.05%)
  with 0 shares.** The gap narrowed from 8.6x to 5.2x only because his own week was quieter, not
  because the bot improved. **The bot cannot make this content. Only Memo can.**
- **🟢 Followers moved for the first time in months, and Facebook moved a lot.** Instagram **817 → 826
  (+9)** over the 60-day window, Facebook **217 → 318 (+101)**. The Facebook jump is not reach — the
  page took **15 rows, 44 total reach and 0 engagements** this week. **Do not cite either as growth**
  and do not spend a caption pass on Facebook; keep posting so the page looks alive.
- **⚠ `template:listing` is still n=3 and `theme:custom` n=5**, both flagged unmeasurable by
  `insights.json`'s own n≥4 rule, at **1.96% and 2.43%** — the two highest readings of anything. Added
  to the Dec 22 reel, the pattern is now three weeks consistent in direction and still thin in n.
  **When Memo has a listing, it goes out — and it should go out as a reel he narrates, not only as a
  bot carousel.**
- **🟢 Nothing was silently dropped on the feed.** No `missed` state on any Instagram, Facebook or
  LinkedIn row Dec 21–27. The three Dec 22 Facebook `skipped` states carry the detail *"already past
  when Facebook was switched back on"* — a one-off from the switch-on, resolved from Dec 23. One
  Instagram row was late: **Dec 23 `s1` posted 67 minutes behind schedule.**
- **🔴 TikTok has `missed` on every reel since drafting came back: Dec 24, Dec 25 and Dec 27 `r1`, 3
  of 3.** Scribe wrote `captions.tiktok` on all three; the push is what failed, silently, with no
  error recorded. **Per §7 rule 11 a `missed` is a silent drop and this one is three for three.**
- **🔴 Dec 23 ran two feed items, not three.** `queue/2026-12-23/` has `c1`, `r1`, `s1` and **no
  `c2`** — the Canva task did not write it — and **no `p1` fallback was written either**, so the 12:05
  slot was simply empty. The fallback rule exists for exactly this and did not fire.
- **⚠ `queue/2027-01-03/c1` carries `Comment HOMES`, which the engagement bot does not answer.**
  `bot.validate` warns on it. It is **queued, not published** — there is still time. **The Canva task
  wrote it; Mentor does not edit queue content, so this is Memo's to change** to one of RATES, BUYER,
  SELLER, VALUE, PROP 19, AGREEMENT, MATH, INVEST, BDAY.
- **⚠ `PLAN` may be a dead keyword too.** It is in `bot/validate.py`'s allowlist and in playbook §5's
  list, but Scribe's Dec 24 note records that the engagement bot has **no handler** for it. **Nothing
  in this repo can confirm either way** — the handler config is not here. Until it is confirmed, **no
  row this week uses `PLAN`**, and Memo should check it.
- **🟢 Memo's Nov 27 ask is being served, finally, and it took nine weeks.** "What's changing in 2027"
  is now running day by day on `c2`: Dec 26 ran the FHA 2027 loan limits, Dec 28 runs SB 908 (HOA
  window rules, effective Jan 1, 2027). **The ask is no longer unwritten.** It keeps being flagged
  only until the series stops.

### Seasonality this week — the January register opens

- **Property tax.** Nov 1, Dec 10 and the Jan 1 lien date all ran. The **Feb 1 second installment** is
  the next live one — **plan it for the week of Jan 12**, not now.
- **The January listing wave, "should I wait until spring", conforming loan limits and the
  order-of-operations post are all burned.** The January register is served this week by **Fri `r1`**
  (insurance renewals), **Sat `s1`** (homeowner protection) and **Mon `s1`** (what a buydown is), not
  by a new-year-energy row. **No resolution framing anywhere** — it is not his register (§2).
- **New Year's Day falls on Friday.** Keep Fri short and human. `c1` that day is already the
  market_update offer carousel (city appreciation since 2016), so **Fri's rows stay off price history,
  appreciation and anything that reads as a market call.**
- **`data/market/ca_cities.json` is still spent for new rows.** Every cut of it has run inside 120
  days. **No city or county market number this week.** It comes back when C.A.R.'s December report
  lands in mid-January. The `stat` directive is met with a rate print instead (Mon `r1`).

### Four source-dependent rows, marked ⚠, one per day, on four different days

Tue, Fri and Sun need **no fetch at all**. **Search first, never type a host** (§7 rule 14) — a link
handed back by a `WebFetch` is not search-first. **Every ⚠ row below names its no-fetch swap, and
every swap has been checked the same three ways.**

---

### Tue Dec 29 — agents and buyers. **The Wednesday Spotlight moves here.**

Already queued: `c1` = the cash offer that comes in about 10% under an as-is listing; `c2` = Bell
Gardens rent cap, Ord. No. 925. **Nothing below touches cash offers, as-is sales, rent caps or
anything a landlord does.** **Wed Dec 30 has `m1` and therefore no `r1` slot, so the Wednesday
Spotlight (§7 rule 8) runs today instead** — the series keeps two a week and does not lose one to the
meme calendar.

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | agent_attraction | `spotlight` **#16: how Memo reads a newer agent's first written offer before it goes out** — the order he reads it in, what he checks against the listing's own published terms, and what gets fixed before it is sent. **Deliberately structural, not conversational:** #14 (the Dec 23 debrief row) and #15 (the Dec 27 price call) were both coaching-through-a-conversation rows, and a third in a row would make the series one note. This one is about a document. **Memo's own practice only; name no Epique program, perk, benefit, tool or figure**, which is also what keeps this row fetch-free. **No income language, "subject to plan terms" on anything plan-related, never run down another brokerage, and nothing implying any particular offer should be written any particular way.** Checked all three ways Dec 27: `bot.seen` clean, `--terms 'review.{0,20}offer before\|check the offer\|writing an offer\|before you submit'` zero in captions and four unrelated queue hits read in full (Nov 22 Mello-Roos, Nov 21 house-hacking, Nov 15 price-cut share, Dec 10 Agoura Hills). CTA `MATH`. Send line: "Send this to the agent writing their first offer this month." Log to `spotlight-log.csv`. No fetch. |
| s1 | story | buyer_education | `explainer`: **a lis pendens** — a notice recorded against a property stating that a lawsuit claims an interest in it, which is why it turns up in a title search, and which **does not by itself decide anything about who owns what.** The day's education piece. ⚠ **Steer:** Dec 22 `s1` taught the preliminary title report and its exceptions section seven days ago — **the hook must be the recorded notice itself, not the report it shows up on**, and the report gets at most a passing clause, never a re-teach (the Dec 24 `r1` precedent). **No fee figure, no form number, no timeline, no claim about what any court will do, and nothing that reads as advice to anyone in a dispute.** `subhead`: "General information, not legal advice. Ask your own attorney." Checked all three ways Dec 27: zero on `lis pendens` and on `notice of pending action\|pending lawsuit on title` in captions **and across every queue YAML.** CTA `BUYER`. No fetch. |

### Wed Dec 30 — investors. **`m1` is the third feed item, so there is no `r1` and no Spotlight.**

Already queued: `c1` = the order of buying a first home; `c2` = why an online estimate is not a value;
`m1` = the pre-made meme. **Scribe writes `s1` only.** Nothing below touches first-home order of
operations or home-value estimates.

| # | kind | track | angle |
|---|---|---|---|
| s1 | story | investment | `explainer` ⚠: **the due-on-sale clause, and why deeding a rental into an LLC does not move the loan** — the deed and the note are two different things, most notes let the lender call the balance due if title transfers, and the federal exceptions that stop a lender doing it are a specific list that a plain transfer to an LLC is not on. **The week's only investor row — it must not be cut.** **One source, search first, never type the host** (Garn-St Germain, 12 U.S.C. §1701j-3, via a federal source; CFPB's own explanation of the clause is the second-best route). **No figure, no rate, no claim about what any particular lender will do, no attorney or lender named, and nothing that reads as advice on how anyone should hold title.** `subhead`: "General information, not legal or lending advice. Ask your lender and your attorney." Checked all three ways Dec 27: zero on `due.on.sale\|transfer to an LLC\|title in an LLC` in captions **and across every queue YAML.** **No-fetch swap:** `explainer` on **what a "certificate of trust" is** — the short document a trustee gives escrow in place of the whole trust, proving authority without exposing the terms. Banked, and **re-checked clean today against the queue YAML as well** (see Banked, below). CTA `INVEST` either way. |

### Thu Dec 31 — buyers and trustees. **`process` lands here, and so does the 15-minute offer.**

Already queued: `c1` = whether the company making the cash offer is really the buyer (contract
assignment). **`c2` is not yet written — Scribe must read it on the night it writes**; if it is still
missing, the fallback is `p1` at 12:05 (stop list: prefer `myth`, `stat`, `compare`, `process` — take
a bench row, never `spotlight`, `quote`, `cta`, `explainer`). Nothing below touches cash offers or
assignment.

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | buyer_education | `process` ⚠: **how taking over a seller's existing loan actually runs, step by step** — the buyer applies to the **servicer**, not to a new lender; the servicer underwrites the buyer against the existing note's terms; the gap between the remaining balance and the purchase price has to be covered from somewhere; and only certain government-backed loan types allow it at all. **This is the day's `process` requirement, the one Memo asked for on Oct 28.** **The day's client-facing row: keep its own `BUYER` keyword and add `cta_sub: tidycal.com/memorialdinh/15-minute-call`** — the weekly offer. **One source, search first, never type the host** (HUD or VA on which loans are assumable and on servicer approval). **No rate, no payment comparison, no figure, no lender or servicer named, no claim that any buyer or property will qualify, and no suggestion that an assumption is cheaper than a new loan** — that is a rate claim. Checked all three ways Dec 27: zero on `assumable\|loan assumption\|assume the loan` in captions **and across every queue YAML — the cleanest candidate of the eleven checked.** Send line: "Send this to whoever is shopping for a loan right now." **No-fetch swap:** `myth` on **a HELOC on the home you already own** (moved up from Sun `s1`; see that row for the steer). |
| s1 | story | community | `explainer`: **what a "certificate of trust" is** — the short document a trustee hands escrow in place of the whole trust, which proves who has authority to sign without exposing the trust's terms to a buyer. **The week's inheritor / trustee row — it must not be cut.** Gentle and procedural per §3, not a pitch. **Banked since Dec 20 and re-checked today against every queue YAML as well as captions — zero hits anywhere**, which is how Scribe asked for the bench to be re-cleared. ⚠ **Steer:** Dec 27 `s1` ran the revocable transfer on death deed and Nov 13 `p1` ran what a successor trustee can sign before a court signs off. **This row is about the document escrow asks for, not about probate, not about a court, and it says nothing about vesting, joint tenancy or survivorship.** **No fee figure, no form number, no timeline, no claim about what any escrow or title company will accept.** `subhead`: "General information, not legal advice. Ask your own attorney." CTA `SELLER`. No fetch. |

### Fri Jan 1 — New Year's Day. Sphere and past clients. Keep it short and human.

Already queued: `c1` = the market_update offer carousel (how much the typical home in his cities is up
since 2016). **`c2` is not yet written — Scribe must read it on the night it writes**; fallback `p1`
at 12:05. **Nothing below touches appreciation, price history or anything that reads as a forecast**,
and **no resolution or new-year-energy framing anywhere** (§2).

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | community | `myth`: **your homeowners policy covers what it costs to rebuild the house, not what you paid for it.** The two numbers are different and move independently — the policy is written around the cost of materials and labour to rebuild, the purchase price includes the land, and a policy bought years ago can sit below today's rebuild cost. **The sphere / past-client row — January is when renewal declarations arrive, which is the whole reason it is here.** **Steer:** Dec 18 `c1` ran earthquake insurance and the CEA, Dec 14 `c3` ran flooding and what a standard policy leaves out, Dec 15 `s2` ran the home protection contract, and Nov 26 `r2` ran where-are-your-documents. **This row names no peril, is not about what is excluded, and is not about where the paperwork lives** — it is about one number on the declarations page. **No figure, no percentage, no insurer named, no claim about anyone's policy or what any insurer will pay**, and the reader is told to read their own declarations page and ask their own agent. Checked all three ways Dec 27: zero on `replacement cost\|dwelling coverage\|rebuild cost\|coverage A` in captions, and all six queue hits read in full (Dec 18 earthquake, Dec 14 flooding, Dec 8 ×2 rent law, Nov 18 closing documents, Nov 26 documents, Dec 16 reserve study) — **none teaches this mechanic.** CTA `VALUE`. Send line: "Send this to whoever just got their renewal in the mail." No fetch. |
| s1 | story | motivation | `quote` — **the week's one** (§7 rule 5). The clarity register: **"The question you're embarrassed to ask is usually the cheapest one."** **Deliberately in a register none of the twelve prior quotes used.** Scribe's Dec 24 queue sweep found the number-and-readiness register has run six times in eight weeks (Oct 26, Nov 3 ×2, Nov 26, Dec 3, Dec 13), Dec 17 was about explaining a decision and Dec 24 was closing day being the shortest day — **this one is about asking, and it is the only one that is about the reader's embarrassment rather than their numbers.** **No hype, no "manifest", no "grind", no urgency, no deadline, no resolution framing of any kind, no promise about anyone's outcome, and no figure.** `subhead` keeps it to one plain line. No fetch. |

### Sat Jan 2 — homeowners. **`m1` is the third feed item, so there is no `r1` and no humor row.**

Already queued: `m1` = the pre-made meme. **`c1` and `c2` are not yet written — Scribe must read them
on the night it writes**; if both are still missing, the fallbacks are `p2` at 07:05 and `p1` at 12:05
and the day still has three feed items with `m1`. **Scribe writes `s1` either way.**

| # | kind | track | angle |
|---|---|---|---|
| s1 | story | community | `explainer` ⚠: **California's automatic homestead exemption and what it protects** — a share of the equity in a person's own home that is protected from a general creditor's forced sale, which applies without filing anything, and which is **not** a property tax break. **One source, search first, never type the host** (California Courts self-help, or leginfo for Code Civ. Proc. §704.710 et seq.). **Do not state the amount without the page** — the figure is indexed and changes, so if the page cannot be read search-first, take the swap rather than quote a number from memory. ⚠ **Steer, and this is the important one:** the **Homeowners' Exemption** (the property tax reduction) is on the burned list and is a *different thing with almost the same name.* **The row must say so in one line** and must not be written as a tax row. **No fee figure, no claim about what any creditor or court will do, no bankruptcy advice, and nothing that reads as advice to anyone in financial trouble** — if the register starts drifting toward hardship, cut the row and take the swap. `subhead`: "General information, not legal advice. Ask your own attorney." Checked all three ways Dec 27: zero on `homestead` in captions **and across every queue YAML.** **No-fetch swap:** `explainer` on **whether you can tour a home listed "coming soon" before it goes active** — banked, and re-checked clean today against the queue YAML (its one hit, Oct 26 `r1`, is "see it before you list", unrelated). CTA `VALUE` either way. |

### Sun Jan 3 — agents and move-up sellers.

Already queued: `c1` = set your search once so matching homes come to you (and it carries the
**invalid `HOMES` keyword** — flagged above, Memo's to fix). **`c2` is not yet written — Scribe must
read it on the night it writes**; fallback `p1` at 12:05. **Nothing below touches saved searches,
property alerts or how buyers find homes.**

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | agent_attraction | `spotlight` **#17: how Memo has a newer agent answer "how's the market?" with a dated number instead of an opinion** — where the number comes from, that it is said with its period attached, and what the agent does when they don't have one. The Sunday Spotlight per §7 rule 8. **This is a sourcing-discipline row, not a market row: the reel itself states no market figure**, which is deliberate — it is about the habit, and it keeps the day fetch-free. **Memo's own practice only; name no Epique program, perk, benefit, tool or figure. No income language, "subject to plan terms" on anything plan-related, never run down another brokerage.** **And no prediction, no "the market is", no characterisation of where anything is heading** — a reel about not guessing cannot guess. Checked all three ways Dec 27: zero on `how.s the market` in captions **and across every queue YAML**; `--terms 'role.?play\|rehears'` found Dec 27 `r1` (the price call, read in full) and Nov 22 `r1`, so this row stays off call-coaching entirely. CTA `MATH`. Send line: "Send this to the agent who freezes when someone asks at a party." Log to `spotlight-log.csv`. No fetch. |
| s1 | story | seller_education | `explainer`: **a HELOC on the home you already own** — a revolving line secured by the equity in the house, drawn and repaid during a draw period, typically at a variable rate, and underwritten with the existing first loan in the picture. **The week's only move-up-seller row — it must not be cut.** ⚠ **Steer, and it matters:** Nov 1 `r2` ran *"a sale contingency, a rent-back, or carrying both"* and Nov 12 `p1` ran rent-back versus moving twice, so **sell-first-or-buy-first is burned.** The hook is **the instrument**, never the sequencing — no "buy before you sell", no sale contingency, no rent-back, no bridge comparison. **No figure, no rate, no percentage, no lender named, no claim about what any lender will approve, and no suggestion that borrowing against a home is the right move for anyone.** `subhead`: "General information, not lending advice. Ask your lender." Checked all three ways Dec 27: zero on `bridge loan\|bridge financing\|HELOC` in captions **and across every queue YAML.** CTA `SELLER`. No fetch. |

### Mon Jan 4 — the rate print and buyers. **Both carousels are agent rows, so `r1` and `s1` are not.**

Already queued: `c1` = agents, what you kept after your split and cap; `c2` = agents, referring a
client to Memo in Southern California. **Both are agent-attraction**, which is why **neither Scribe row
today is** — the day would otherwise be four agent pieces aimed at one of six audiences.

| # | kind | track | angle |
|---|---|---|---|
| r1 | reel | market_update | `stat` ⚠: **the current Freddie Mac PMMS weekly average for the 30-year fixed, with its as-of date.** **This spends the `stat` directive.** It is here and not on Saturday because **Sat Jan 2 has `m1` and therefore no `r1` slot**, and because this queue is written Sat Jan 2 night — the first one written after a Dec 31 print. **Search first, never type the host.** **The as-of date goes in the `stat_label`, not only the caption** (§5) — a story or graphic carrying a bare figure has no date anywhere. **If the print has not advanced past the Dec 17 number that Dec 19 `r1` already ran, do not rerun it** — take the swap. **No prediction, no "rates will", no comparison to a forecast, no payment example, no lender named, and no suggestion about when anyone should act.** Three rate rows have run in the last 16 days (Dec 19 PMMS, Dec 21 C.A.R. November), so this is the first in 14 days and inside §7 rule 6. Send line: "Send this to whoever asks you about rates every week." CTA `RATES`. **No-fetch swap, and also the swap if the print has not moved:** `myth` on **whether you can tour a home listed "coming soon"** (banked and re-checked clean today) — switch the track to `buyer_education` with CTA `BUYER` if it is taken. |
| s1 | story | buyer_education | `explainer`: **a temporary rate buydown** — a sum paid up front, often by a seller as a credit, that lowers the buyer's payment for the first year or two before it steps back to the note rate, with the note rate itself unchanged the whole time. **The day's education piece and the day's only buyer row.** ⚠ **Steer:** Oct 25 `p2` and Oct 31 `r2` both name "a rate buydown" in passing as one negotiable item among several, but **neither teaches the mechanic** — judged fresh by hand after reading both in full, which is the §6 standard for a dilution hit. **The row must not be about negotiating credits** (Dec 15 ran seller concession caps by loan type — burned) — it is about what the money does to the payment and that the note rate never changes. **No figure, no rate, no percentage, no payment example, no lender named, no claim about what any seller will agree to, and no suggestion that a buydown is better than a lower price** — that is a comparison that needs numbers. `subhead`: "General information, not lending advice. Ask your lender." Checked all three ways Dec 27: zero on `buydown\|buy.down\|2-1 buy` in captions, two queue hits read in full. CTA `BUYER`. No fetch. |

---

## The carousel bench — checked fresh, for the Canva task and for Memo

**Not Scribe's rows.** `c1` and `c2` come from the Canva carousel task. These are checked and ready so
a day never gets planned blind, in rough priority order:

| # | kind | track | angle |
|---|---|---|---|
| c2 | post | laws_and_updates | **Keep the Jan 1, 2027 effective-date series running.** Dec 26 ran the FHA 2027 loan limits and Dec 28 runs SB 908 (HOA windows). **Which other California chaptered bills take effect Jan 1, 2027**, what each changes and who it affects — plus any bill that has passed one house and is **not law yet**, with its exact status in plain words. **Every bill number and status from `leginfo.legislature.ca.gov` the same day, search-first. Never call a pending bill a law and never predict whether it passes.** Note: leginfo has failed at the site on four consecutive Scribe nights, so **have a kind-C city-rules row ready as the swap.** |
| c1 | post | local_spotlight | **Origin-story carousel, one city, never twice** (HOOK RULE 4). Unused and nearest to his service areas: **Lomita, Hermosa Beach, Manhattan Beach, Norwalk, Downey, Bellflower, Paramount, La Palma, Hawaiian Gardens.** Every fact from the city's own site, read that day. **Places and history only, never who lives there.** `track:local_spotlight` is still the best-performing subject the bot touches (n=22, 1.62%, and the highest save rate of any track). |
| c1 | post | buyer_education | **What a probate referee is and does in a California probate sale.** Re-checked today all three ways: zero on `probate referee` in captions **and across every queue YAML.** `--plan`'s 50% threshold fires on it against unrelated captions — a textbook dilution false positive (§6). **Judged fresh by hand.** Needs one official source. |
| c1 | post | buyer_education | **What a "cloud on title" is and how it surfaces before closing.** Banked Dec 13. ⚠ **Now overlaps Tue Dec 29 `s1`** (a lis pendens is one kind of cloud) **and** Dec 22 `s1` (the preliminary title report) — **do not run it before mid-January**, and when it runs, it must not re-teach either. |
| c1 | post | seller_education | **What a seller's "disclosure package" is and why it arrives as a stack.** ⚠ Unchecked — Dec 23 `s1` (escrow holdback), Dec 27 `c1` (death disclosure, Civil Code 1710.2) and the burned Transfer Disclosure Statement row all sit next to it. **Needs the full three-way check before anyone plans it.** |

---

## Audience balance across the week (playbook §3 and §7 rule 2)

Twelve rows: five reels and seven stories. **Two `m1` days cost the week two reel slots** — that is why
there are five reels and not seven.

| Audience | Rows |
|---|---|
| First-time buyers | Tue `s1`, Thu `r1`, Mon `s1` — **3** |
| Move-up sellers | Sun `s1` — **1**, and it may not be cut |
| Investors | Wed `s1` — **1**, and it may not be cut |
| Inheritors / trustees | Thu `s1` — **1**, and it may not be cut |
| **Agents** | Tue `r1`, Sun `r1` — **2** |
| Sphere / past clients | Fri `r1`, Sat `s1` — **2** |
| Motivation (serves everyone) | Fri `s1` — **1** |
| Everyone (the rate print) | Mon `r1` — **1** |

**No audience is at zero**, second week running. **Move-up sellers are at one and that is the weak
spot** — Dec 30 `c2` (home value) and Dec 31 `c1` (cash-offer assignment) both serve them from the
carousel slots, which is the only reason one Scribe row is defensible. **Sphere / past clients go from
one to two** on purpose: Memo's own camera reaches them better than the bot does, and January
(insurance renewals, equity questions) is when they actually have a question. **Buyers drop from four
to three** to pay for it. **Agents hold at two** — Memo's Oct 28 instruction, and `track:agent_attraction`
is still the weakest track with n≥20 (n=34, 0.27%, zero saves, zero shares); Mentor does not overrule
the instruction, but it is reported every week.

## Directives applied, and which choice each one drove

| Directive (`data/insights.json`, updated Dec 27) | Where it lands |
|---|---|
| "The `stat` template gets shared most. Use it at least once today." | **Mon Jan 4 `r1`** — the fresh PMMS print. It is a rate row and not a market-data row because **every city and county cut in `ca_cities.json` has run inside 120 days.** `template:stat` is n=38 at 3.17% with a 2.63% share rate, the highest share rate of any template, which is the one thing that speaks to the send gap. |
| "Local Spotlight gets saved the most (0.12% of reach). Write at least one piece built to be saved: a checklist, a number worth keeping, or a comparison." | `checklist` is dropped everywhere by the Dec 18 plan, so it cannot be met as written. Met instead with **Thu `r1`** (an ordered process worth saving, carrying an explicit save prompt) and **Mon `s1`** (a mechanic worth keeping). **The local-spotlight track itself rides `c1`**, where it is the best subject the bot touches, and the carousel bench carries an origin-story row to keep it fed. |
| "Write an extra Untagged piece and one fewer Birthday Club piece." | **The Untagged half is an artifact** — 221 of the scored rows are Memo's own camera, which the bot cannot write. The Birthday Club half is applied: **no Birthday Club row this week.** |
| "Stop using the `cta` template for now — it runs at 0.0% against `stat` at 3.2%." | **No `cta` template anywhere.** The weekly 15-minute offer rides **Thu Dec 31 `r1`** as `cta_sub`. |
| Tip: "Best-performing look: graphite (3.0%). Weakest: goldrush (0.1%)." | **Not applied, deliberately** — and note that Dec 24 `s1` rendered in `goldrush`. `design.theme` is never set: the renderer's no-repeat rule is worth more than a theme reading on an account this reach-starved, where `graphite`'s 3.0% rests on one Facebook row with a single share. |
| Tip: "Not enough data yet to judge `template:listing` (fewer than 4 posts)." | **Applied as far as Mentor can:** the plan says in the Dec 22 finding that a listing goes out whenever Memo has one, and that it should go out **as a reel he narrates.** The bot cannot originate listings. |

## Banked and checked fresh — use these when a ⚠ item can't be sourced

Re-run on Dec 27, 2026 through `bot.seen`, a `--terms` scan, a bare-subject-noun scan **and a grep of
every `queue/*.yaml`** — which is what Scribe asked for in the Dec 28 market note after the caption
truncation was found. **All four remaining bench rows came back clean; one was spent this week.**

- **What a "certificate of trust" is** — the short document a trustee gives escrow in place of the
  whole trust. **Clean. Planned as Thu Dec 31 `s1` and as Wed's no-fetch swap.**
- **Whether you can tour a home listed "coming soon" before it goes active.** **Clean** — its one queue
  hit (Oct 26 `r1`, *"see it before you list"*) is unrelated. The Sat and Mon no-fetch swap.
- ~~**The deed-copy solicitation letter**~~ — **SPENT**, Dec 28 `s1`.
- ~~**A listing agreement's protection period**~~ — **STRUCK Dec 26 by Scribe: burned.** Taught as item
  4 of `queue/2026-11-15/r1.yaml`'s caption, which `posts.csv` could not show because **it truncates
  every caption at 140 characters.** This is the finding that changed the method.

**Needs one source — and search first, never a typed URL:**
- The California automatic homestead exemption and what it protects. **Clean.** Planned Sat Jan 2 `s1`
  — and it is **not** the Homeowners' Exemption, which is burned.
- What a probate referee is and does in a California probate sale. **Clean.** On the carousel bench.

**Killed in checking this week — eleven, do not re-plan these:**

**The queue grep caught nine of the eleven that `posts.csv` could not see.**

- **The escrow / impound account.** `--terms` returned **zero** in captions, and the topic ran **eight
  days ago** — `queue/2026-12-19/s1.yaml` is an explainer on exactly it, and `queue/2026-11-17/s2.yaml`
  before that. **Stories carry no caption at all**, so no caption scan can ever see one. **Burned.**
- **A tenant estoppel certificate.** Taught directly in `queue/2026-11-28/c1.yaml`. **Burned.**
- **A rate lock and a float-down.** Oct 29 `r1`, *"A rate lock isn't a promise. It's a deadline."* **Burned.**
- **A back-up offer.** Nov 14 `r2`, *"You're not out. You're just not first."* **Burned.**
- **Mortgage insurance ending without paying off the loan.** Nov 22 `p1` ran the exact teaching.
  **Burned.**
- **How a counter-offer works.** Nov 4 `p2`, *"A counter-offer is not a negotiation step. It's a reset."*
  **Burned.**
- **An HOA reserve study.** Dec 16 `s1` and Oct 28 `r3`. **Burned.**
- **Verifying wire instructions by phone.** Taught as a step in Nov 11 `r1` **and** Nov 28 `c2`. A
  standalone row is the same lesson a third time. **Burned.**
- **Letters Testamentary / an executor's authority.** Nov 13 `p1` (what a successor trustee or executor
  can sign) and Nov 29 `r2` (*"Authority first"*) both teach it. **Burned.**
- **FIRPTA withholding on a foreign seller.** Zero hits on `FIRPTA` anywhere — **and killed anyway.**
  Dec 2 `c1` ran California's own 3⅓% FTB withholding with Form 593, 31 days ago. Different statute,
  agency and form; **the same plain-English mechanic** (escrow holds back a share of the price and
  sends it in). **This is exactly the Dec 20 lesson — scan the mechanic, not the term of art — applied
  before publication instead of after.** Burned-adjacent; do not plan it before February.
- **Buy-before-you-sell as a framing.** Nov 1 `r2` and Nov 12 `p1`. **Burned** — which is why Sun `s1`
  is the instrument and not the sequence.

**🔴 And one that needs Memo or next week's Mentor to settle: "what a quitclaim deed does" is on the
burned list below, and nothing in this repo supports it.** `grep -rniE 'quitclaim|quit claim'` across
**every** `.yaml`, `.csv` and `.md` in the repo returns **zero hits outside this file's own burned
list** — it appears in no caption, no queue item and no topic-log row. It was planned as Fri Jan 1
`r1` and **pulled anyway**, because the one blind spot the three-way check still has is the body of
Memo's own pre-bot captions, which `posts.csv` truncates at 140 characters and which no queue YAML
covers. **Either it was published before this bot existed and the burned entry is right, or the entry
is an error and a good topic is sitting idle.** Memo is the only one who can say which.

## Spotlight subjects — #15 published Dec 27, #16 and #17 planned

The series restarted Dec 20 at #13. **#16 is Tue Dec 29** (moved off Wednesday, which has `m1` and so
has no reel slot) **and #17 is Sun Jan 3.**

**Burned, do not repeat within 30 days:** the AI toolkit, the brokerage comparison calculator, the
RevShare calculator, the team calculator, lead and marketing programs and the technology fee, stock
awards / Double Stock Award / Power Award / declining caps / 401(k), Power Coaching and Forever
Mentorship, CliqueOffers, Power Academy, transaction and compliance support, Power Summit, the cap and
fees after cap, agent benefits and health insurance, the first 30 days with Memo's team (#9), Power
Wednesday (#10), Arbres and the tree-per-sale programme, the four questions worth asking any brokerage
(#11), the weekly accountability check-in (#12), what Memo does when a deal falls apart (#13, Dec 20),
**the listing-appointment debrief (#14, Dec 23)** and **prepping the first price-reduction call (#15,
Dec 27)**.

**⚠ Three of the last four Spotlights have been "how Memo coaches an agent through a conversation."**
#14 was a debrief, #15 was a call, and #17 is an answer someone gives at a party. **#16 is deliberately
structural — a document, not a conversation — to break the pattern**, and the next run should keep
alternating. A series that is one shape stops being a series.

**Left unused:** local meetups and culture; how Memo decides which new lead an agent calls back first
(checked clean Dec 20, still banked); what Memo has an agent track for 30 days before changing
anything (adjacent to #12 — needs checking); and **the Epique Asian Network** — which is real and
fresh, and is **held back again on purpose.** It needs an official Epique page read the same day, it
must describe a professional network for agents and say **nothing about anyone's national origin**, and
it must never imply what languages Memo speaks. With a Fair Housing defect still live from Nov 24,
this is still not the week to write the one Spotlight whose subject touches a protected class. **Keep
it benched until Memo says otherwise.**

## Burned — already covered, do not plan

On top of the list in CONTENT_BRIEF: price per square foot, "is the price negotiable", "price vs terms
vs timing on an offer", "should I wait until spring", HOA dues, rate locks, how co-buyers hold title,
what a quitclaim deed does *(see the flag above — unsupported by anything readable in this repo)*,
price bands and search filters, escrow week by week, the seller net sheet, earnest money, discount
points, the Homeowners' Exemption, special assessments, the sell-first myth, the five numbers before a
rental offer, 30-year vs 15-year, the Nov 1 property tax installment **and the Dec 10 delinquency
date**, what a seller sees when an offer lands, the November calendar, owner's vs lender's title
insurance, days on market and what resets it, median days on market across Long Beach's ZIPs, median
days on market by SoCal county, escalation clause vs a higher offer, the appraisal coming in under the
purchase price, the seller credit vs price reduction, contingent vs pending, months of supply by SoCal
county, the Long Beach two-year ZHVI move, the Long Beach price-cut share as a single-city row, the
eight-city price-cut share, the median price per square foot, what a lender verifies, cap rate vs
cash-on-cash, what happens if the buyer backs out after contingencies are removed, the seller rent-back
after closing, the Transfer Disclosure Statement line-by-line read, "as-is" and the duty to disclose,
mortgage insurance and the 20-percent myth, owned vs leased solar, online estimates vs closed sales,
the first 72 hours after acceptance, the Closing Disclosure read, the five things not to do between
acceptance and keys, who pays for the termite report, the appraisal contingency, prorations at closing,
the buyer representation agreement, city-by-city active listings year over year, the cash-offer myth,
the Loan Estimate form, **the escrow/impound account, the tenant estoppel certificate, the back-up
offer, the counter-offer reset, the HOA reserve study, verifying wire instructions by phone, an
executor's authority, FIRPTA, and buy-before-you-sell as a framing** — and everything in
`queue/2026-11-02/` through `queue/2026-12-28/`, which now also includes the year-end house file,
Spotlight #12 through #15, the January listing order of operations, the DSCR loan, rate shopping and
credit inquiries, the December clarity quote, the supplemental property tax bill, close of escrow vs
recording, the Dec 3 / Dec 10 / Dec 17 PMMS prints, the one-more-document meme (**published Dec 26 as
`m1`**), partition actions among heirs, who to call first when a house is inherited, the 1031 clocks,
the VA funding fee, the LA County documentary transfer tax, home acquisition debt and the mortgage
interest deduction, the pre-1978 lead disclosure, the escrow-account analysis in January, the gift of
equity, occupancy on a duplex loan, the notice to perform, the step-up in basis, the inherited loan and
successor in interest, the pre-rain walk-around, defensible space, the flood-zone check, earthquake
insurance and the CEA, Form 1099-S, the CFPB servicing rule, the IRS under-15-day rental rule, repairs
vs improvements on a rental, seller concession caps by loan type, the successor trustee, the median
sale price, the $1M-plus share of California sales, the Jan 1 lien date, "back on market", the home
protection contract, the estate-sale company, the holiday travel walk-around, **the preliminary title
report, the escrow holdback, the FHA 203(k) Limited cap, what the title company does before closing,
the home-inspection pass/fail myth, the mortgage recast, the comparable rent schedule (Form 1007), the
revocable transfer on death deed, the death-on-the-property disclosure, the FHA 2027 loan limits, SB
908 and the deed-copy solicitation letter**, and the city-rules carousels for Redondo Beach, El
Segundo, Cypress, Cerritos, Agoura Hills, Aliso Viejo, Alhambra, Anaheim, Arcadia, Brea, Artesia,
Buena Park, Avalon, Costa Mesa, Dana Point, Baldwin Park, Fountain Valley and Bell Gardens.
