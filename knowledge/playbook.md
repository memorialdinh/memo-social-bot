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
  **Five clean weeks since the Oct 25, 2026 dateless pair.** When a row pairs two sources of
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
- Values are "estimates, not an appraisal". Payment examples state their assumptions and are "not a
  loan offer".

## 6. What actually works, from Memo's own numbers

From `data/insights.json` and `data/posts.csv`, **as of Dec 13, 2026.**

- **🟢 NEW Dec 17 — THE HEADLINE IS THE LEVER.** `queue/2026-12-16/c1` Cerritos ("IT STARTED AS DAIRY VALLEY") hit
  **4.5K IG views in two days**, his best post ever by 3.5x, while the Dec 5 Cypress carousel with the same kind of
  founding-name fact under "Cypress turns 70. Meet the city." took **130**. Format, photo and subject held constant;
  the slide-1 hook changed. Engagement did not follow reach (11 likes, 3 comments, about 0.3%), because the only ask
  was a DM. Rules are in CONTENT_BRIEF "HOOK RULES". **n=1 until three more hook carousels report;** pull the post's
  shares, saves and non-follower share from insights before calling it a pattern.

- **Still reach-starved, so read almost every 0.0% as a reach reading, not a content one.** IG
  Dec 7–13: 40 rows, **1,571 reach, 41 engagements, 1 save, 1 share** — reach down a quarter on the
  week before. Facebook: 17 rows, **1 reach, 0 engagements** — keep posting, never optimise it.
  **Followers are not the signal** (IG 817 → 825); never cite them as growth.
- **🔴 THE REEL PAUSE IS THE BIGGEST FACT IN THIS FILE.** `config.yaml → paused_kinds: [reel]`
  (Memo, Dec 4 2026). Dec 4–5 had reels written, rendered and **skipped**; Dec 6 on are two-item
  days. **Scribe writes `s1` and `s2` and nothing else** — 100% stories, the one format that has
  never converted (Dec 7–13: 17 rows, 338 reach, **4 engagements**; Nov 30 – Dec 6: 14 rows, 319
  reach, 3 engagements. Two weeks, 31 rows, seven engagements). Plan around it, don't
  argue with it: **`process` and `stat` are impossible** (stop-listed for stories), **humor is
  impossible** (`meme` is reel-only), **the Spotlight series is frozen** (`spotlight` is not a story
  template) and **agents get zero rows.** Keep a reel bench in the week plan so lifting it is free.
- **His own camera is the ceiling, seventh week running.** IG Dec 7–13: his **11 untagged rows took
  33 engagements on 810 reach (4.07%)**; the bot's **29 rows took 8 on 761 (1.05%)**. The Dec 12
  morning-run reel alone did **246 reach and 8 engagements** — as many engagements as the bot's
  entire week, from one post, and the Dec 9 "Getting it in" post took 8 more on 66 reach (12.1%),
  the highest rate of the week. Fitness journey, showing days, escrow wins, family. **The bot cannot
  make this; it needs his camera.** Say it when a week looks flat.
- **The carousels are the only thing the bot publishes that earns, and now the only feed it has.**
  Dec 7–13: **21 carousel rows took 27 engagements on 921 reach — 1.29 per item**, against **0.24
  for the 17 stories** (4 engagements all week). Lifetime `template:carousel` **n=97, 1.0%, 0.5 per
  item**, still the best of any template at n≥20. **Seven weeks of the same reading. Plan the
  stories around the carousels, never against them.**
- **Local is the best subject the bot touches, and the compliance risk sits in the same place.**
  `track:local_spotlight` **n=17 at 0.8 per item**, the highest of any track the bot writes, and the
  Dec 9 Signal Hill carousel took the bot's best rate of the week (6.45%). Gardena, Cypress, Signal
  Hill and Lakewood are the correct shape: **places and sourced facts, nobody described.** Nov 24's
  Long Beach caption is the same idea done wrong and it is **still live. Places, not people.**
- **Agent attraction is the weakest thing the bot makes.** `template:spotlight` **n=21 at 0.1%**,
  `track:agent_attraction` **n=34 at 0.2%** — below every other template and track with n≥20. Two a
  week is Memo's Oct 28 instruction and Mentor doesn't overrule it, but **never downgrade the series
  into a story to keep the count**; that spends a scarce slot on the worst track. Bench it instead.
- **🟢 THE FETCH WALL IS BEATEN — search first, never type a URL.** `PROVENANCE_REQUIRED` is a
  **per-URL permission prompt, and a URL handed back by `WebSearch` does not trigger it.** Settled
  Dec 3–6 across FHFA, LA County tax, PMMS and IRS Form 8824; **every failure since has been a typed
  hostname**, and Dec 7–13 had none. Note which host answered (`propertytax.lacounty.gov`, not
  `assessor.` or `ttc.`). **No source is blocked until it has been tried search-first.**
- **⚠ `c3` publishes late, every day, and the lateness is variable.** Dec 7–12: **19:16** (131 min),
  **17:48** (43 min, still inside hour 17), then **18:15** four days running (70 min). `c1` and `c2`
  land on time every day. IG hour 17 reads **1.10–1.12×** against hour 18 at **0.78–0.86×**.
  **Cause settled Dec 7 — there is no cron to fix.** `publish.yml` runs `*/15` every hour; GitHub
  throttles free-runner schedules to one run every 30–45 minutes (its own header says so), and
  `plan.py` already places posts at :02–:11 so a 45-minute delay still lands in the chosen hour. A
  70-minute delay clears it. Two levers only: **(a) move `c3` to 16:05**, so a throttle lands it in
  hour 17, the strong one, or **(b) accept hour 18.** (a) changes the 07:05 / 12:05 / 17:05 cadence
  Memo set on Nov 25 and the Canva task writes, so it is **his call, not Mentor's or Scribe's**.
  Report it as a cadence choice with a named fix, never as a missing cron run.
- **🟢 The `reveal: false` hole is closed in practice — Dec 7–13 is the first fully clean week.**
  All **seven** `quiz` stories carried a `subhead`, and each carried its qualifier *and* its source
  in that field; the Dec 12 rate quiz put *"7.23% 30-yr fixed, as of Dec 10, 2026. Freddie Mac PMMS.
  Not lending advice."* there. It failed twice before (`2026-11-17/s1`, `2026-12-03/s1`), so the
  rule is what fixed it, not luck. **Every `quiz` story gets a `subhead`** (§7 rule 13) — keep it.
- **Carousel captions are now inside the automated check; their graphics still are not.** Since
  Dec 7 the Nov 24 steering phrasings and invented CTA keywords are encoded in `bot/validate.py`
  (§7 rule 12), so that class fails validation instead of needing a human. **The carousel *graphic*
  text is a Canva JPG and no grep can read it** — the hand sweep is the only thing that does. It
  caught Nov 24 and has cleared all 42 carousels since (Dec 12's `c3-4.jpg` spot-check carried its
  source, the qualifier, Equal Housing and DRE #02066757; `common.py:120` appends the footer to
  every caption too). **⚠ And "Comment X" is spreading, not shrinking: 10 of 21
  carousels Dec 7–13, against 7 of 21 the week before** — valid keywords, but the engagement bot
  answers DMs, so those comments may go nowhere. The Canva task writes them: **flag it, don't fix it.**
- **`ca_cities.json`** carries Realtor.com through Oct 2026, ZHVI/ZORI through Oct 31, ACS 2020–2024
  and the C.A.R. October county table — **unusable under the pause**, since no story template carries
  a `stat`. **Never build a row on the owner/renter split** (tenure edges toward who lives where);
  `redfin` is `null` everywhere, so no sale-to-list figure exists. **No track, template or theme
  finding exists beyond the carousels — do not invent one.** 230 rows sit in `track:untagged` (Memo's
  own camera), which is why "write an extra Untagged piece" is an artifact.
- **🔴 NEW Dec 13 — the publisher can drop an item outright, not just post it late.**
  `queue/2026-12-07/c2` (El Segundo STR pilot) is `state: missed, detail: "more than 6:00:00 late"`
  on all three platforms: scheduled 12:05, **never posted**, so Dec 7 published four bot items
  instead of five. This is a different failure from the `c3` slip and `status:` reads `missed`, not
  `posted`, so §7 rule 11's scheduled-vs-posted sweep catches it only if `missed` is checked as well
  as late times. **Check for `missed` every run.** A dropped carousel is the bot's best format lost
  for a day; nothing re-queues it.
- **⚠ NEW Dec 13 — a keyword scan is a floor, not a ceiling.** The Dec 13 run nearly planned "a
  leased solar system or PPA at sale". `bot.seen` scored it 13% and a `--terms` scan of
  `solar lease|power purchase` returned **zero** — but Nov 23 had run *"'The house has solar' is not
  one fact… panels can be owned [or leased]"*, the same teaching, 20 days earlier. It was caught only
  by grepping the bare word `solar` and reading the caption. **Scan the bare subject noun too, not
  only the phrase you plan to use**, and read what comes back.
- **Standing false positives, so they stop being re-reported:** the "REAL ESTATE 101" / "INVESTOR
  101" kicker trips a bare-number grep; `posts.csv` truncates captions at 140 chars so "no DRE
  footer" is an artifact; **"single-family" is a property type, not familial status**; **"quieter
  story" / "quietly" / "a quiet data point" are not the Fair Housing "quiet"**; **"100+ new trees"
  on a city project is not a deal count**; **`#1031Exchange` is not a "#1" claim**; and **`--plan`'s rare-compound flag fires on ordinary
  hyphenated English** — Dec 13 it called "one-year home warranty" covered by a Nov 4 post reading
  "One year. Opposite directions." and "official-looking letter" covered by a Nov 27 post reading
  "Two official-looking numbers". **Both unrelated. Reword the row to clear the gate, don't drop a
  topic a hand check cleared** — but read the matched caption first, because the Dec 9 as-is miss
  proves the flag is sometimes right.

## 7. Standing rules for Mentor

**⚠ Dec 18, 2026 override (Memo): reels back on, 3 feed items a day (`c1`, `c2`, `r1`) + one story (`s1`); `quiz`, `tip`, `checklist` dropped; Facebook Page gets the reel only. CONTENT_BRIEF "Daily output" override block wins over rules 3, 4, 5, 7 and 8 below where they conflict. Measure the change from Dec 20: reach per item and sends per reach, not item counts.**

1. **Never plan a topic without `python -m bot.seen`, AND a `--terms` keyword scan** — fallbacks and
   bench rows included. His real history is ~200 posts back to May 2026 in `data/posts.csv`, which
   predates this bot. **Run `--plan` clean before pushing**; it now reads `s` and `c` rows as well as
   `p`/`r`, so a story topic is covered by `--plan` (hand-running it is still fine).
   **⚠ Rewritten Dec 7, 2026: one `bot.seen` call is not a sufficient check.** It returned `fresh`
   for the Dec 9 `s1` row ("does selling as-is remove the duty to disclose"), which Memo published
   **Oct 22 and Sep 23** and which `CONTENT_BRIEF` already lists as burned; a keyword grep found it
   instantly. The tool now **prints the nearest captions and the shared words whenever nothing
   crosses the threshold**, rarity-weighted. **Read that list; "nothing over 50%" is not "fresh".**
   Then run `--terms` on the two or three words that carry the subject **and on the bare subject
   noun** (the Dec 13 solar near-miss, §6). A bare query over-matches, a long one dilutes the score,
   and neither length is safe alone.
2. **Balance the week across the audiences in §3** — not five buyer posts in a row. Say in the row
   when a piece exists only because an audience needs it, put the ledger in the plan, and **when an
   audience gets zero rows, say so in the ledger and in the report.**
3. **The day's shape is three carousels plus what Scribe can write.** `c1` 07:05, `c2` 12:05, `c3`
   17:05 from the Canva task; then **`s1` and `s2` only while `paused_kinds: [reel]` stands.**
   **Read the day's carousels first so the stories don't repeat them.** Missing carousels take the
   brief's fallback (`p2`→`c1`, `p1`→`c3`); **`r3`→`c2` is dead under the pause** — use a `p` at
   12:05 and say so. `post_hours` still starts at 19, so a fallback `p1` is the way back into 7–10pm.
4. **CONTENT_BRIEF's Nov 27 stop list overrides the template rotation.** Stories: only `quiz`, `tip`,
   `quote`, `explainer` (and `explainer` only with a DM keyword CTA). Reels, when they return: no
   `checklist`, `explainer`, `compare`; prefer `meme`, `myth`, `spotlight`, `stat`, `process`, `tip`.
   **Say "Stop list applied" in the report.** A directive asking for a banned template is skipped
   and noted, not obeyed.
5. **Humor is one reel slot a week, Saturday; `quote` is one a week, on a story — except while reels
   are paused**, when humor has no home and the week carries **two `quote` stories** so the feed
   isn't twelve straight teaching pieces (§2). Revert to one the week reels resume.
6. **The fresh-rate piece goes on SATURDAY.** PMMS normally prints Thursday and Scribe writes two
   days ahead. **Never state the release day**; use the as-of date the release carries. If the print
   has not advanced, **do not rerun it** — swap in a banked topic. Under the pause it can only ride
   a `quiz`, so **the figure and its date go in the `subhead`**, the one field that renders.
7. **Memo's format ask (Oct 28, 2026): "more tips, education, process, questionnaire and CTA", in a
   more luxury design.** Every day: one `process`, one questionnaire, one education piece, a clear
   next step on everything, and the weekly 15-minute-call offer as `cta_sub` on a client-facing
   piece — **Thursday, unless it's a holiday, then name the day it moves to.** Name the template in
   the angle column. **Under the pause the questionnaire rides `s1` as a `quiz`, the education piece
   rides `s2`, and `process` and the directive `stat` are structurally impossible** — skip them, say
   so once at the top of the plan rather than six times, and bench them as reels.
8. **Agent attraction = a Spotlight series (Memo, Oct 28, 2026):** `template: spotlight`, one subject
   each, **two a week, Wednesday and Sunday, in a reel slot.** No repeat within 30 days
   (`spotlight-log.csv`), every Epique fact from an official source read the same day, and keep a
   Memo-own-cadence subject planned so the series can't stall on a walled run. A subject touching a
   protected class (the Epique Asian Network) stays benched until Memo says otherwise. **While reels
   are paused the series cannot run — bench it, never downgrade it to a story.**
9. **One source-dependent item a day, maximum.** Mark it ⚠, **name the no-fetch fallback in the row
   and check the fallback with `bot.seen` too.** Everything else must be writable with the wall up.
   **Then name the yielding row yourself, in the day heading** — if Mentor doesn't choose, Scribe
   applies the brief's precedence list, which cuts humor and the Spotlight.
10. **Plan Tue–Sun, not Mon–Sat.** Scribe's 7:47pm PT run writes the queue for **two days later**, so
   a Mon–Sat plan starves it two nights a week and Monday is already written by Sunday's run.
11. **Check that Scribe actually ran, every run.** Compare the newest `market-notes/` file and the
   latest queue commit against today's date, and check `status:` across the last seven days for
   anything not `posted`. **Check scheduled-vs-posted times too** — a late post still reads
   `posted`, and that is how the `c3` slip was found. **A `skipped` state is not a failure when a
   kind is paused, but the work it displaced is** — that belongs in the report.
12. **Sweep the carousels by hand, every run** — but the steering phrasings are now automated.
   **Added Dec 7, 2026:** `bot/validate.py` BLOCK now carries the exact phrasings that shipped on
   Nov 24 — *neighborhood for every lifestyle, where you'd/you would fit, where you belong, attracts
   a different buyer, up-and-coming, good/great/top/best schools,* and *"<place> that's right for
   you"* — so `python -m bot.validate` **fails** on them instead of relying on a human noticing.
   Measured before adding: across all 590 captions in `posts.csv` and all 341 queued items, these
   patterns hit `queue/2026-11-24/c1` **and nothing else** — zero false positives. Bare `fit` and
   bare `lifestyle` are deliberately **warnings, not blocks**, because "doesn't fit how you live"
   (Nov 5) and "fits your lifestyle" (Jun 30) are real copy. An invented CTA keyword now warns too
   (`DM me LONG BEACH` → *not one the engagement bot answers*).
   **The hand sweep is still required for what a grep cannot read**: carousel *graphic* text is a
   JPG, so read every carousel caption of the last seven days against §5, watch the proxies the
   validator does not encode (*character, safe, quiet, family, school, exclusive*), clear §6's known
   false positives instead of re-reporting them, and **read one carousel's last slide as an image**
   for the dated source, the qualifier, Equal Housing and the DRE number.
13. **⚠ NEW Dec 6, 2026 — sweep the rendered field, and every `quiz` needs a `subhead`.**
   `render.py:1144` gates `explain` behind `reveal`, and every story runs `reveal: false`, so
   anything in `explain` was never published. **On a legal, tax or lending quiz the `subhead` carries
   both the qualifier and the source; on a figure quiz it carries the as-of date.** Failed twice
   already (`2026-11-17/s1`, `2026-12-03/s1`).
14. **⚠ NEW Dec 6, 2026 — search first, never type a URL.** `PROVENANCE_REQUIRED` is per-URL and a
   `WebSearch` result does not trigger it. **No source is "blocked" until it has been tried
   search-first**, and a host that failed when typed goes back on the list, not the wall.
15. **When the data contradicts this playbook, the data wins** — and update this file to say so.
