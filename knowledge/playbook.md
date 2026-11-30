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

Updated by Mentor from `data/insights.json` and `data/posts.csv` each week. **As of Nov 29, 2026.**

- **Still reach-starved, so read almost every 0.0% in `insights.json` as a reach reading, not a
  content one.** Nov 23–29 on Instagram: 56 rows, **2,629 reach, 105 engagements, 2 saves, 3
  shares.** Facebook: 25 rows, **12 reach, 0 engagements** — keep posting, never optimise, never
  spend a caption pass on it. **Followers are not the signal** (IG 817 → 820 in 60 days); never
  cite them as growth.
- **His own camera content is still the ceiling — fifth week running — but the gap halved.** IG
  Nov 23–29: his **18 untagged rows took 89 engagements on 1,375 reach (6.47%)**; the bot's **38
  tagged rows took 16 on 1,254 reach (1.28%)**. **5:1, against 10:1 the week before**, and all of
  the bot's gain came from carousels. The fitness journey, showing days, escrow wins, family.
  **The bot cannot make this — it needs his camera.** Say it when a week looks flat.
- **✅ PROMOTED FROM THIN TO A FINDING: the Canva carousels are the only thing the bot publishes
  that earns.** Lifetime `template:carousel` is **n=24 at 1.24% and 0.7 engagements per item** —
  more than double the next template (`compare`, 0.3), against every rendered template at or near
  0.0. This week **10 carousel rows took 10 of the bot's 16 engagements on 393 reach.** Called thin
  at n=4 on Nov 22; at n=24 over five weeks it is not. **The feed belongs to the carousels — plan
  the reels and stories around them, never against them.**
- **⚠ NEW: local is the best subject the bot touches, and also where the compliance risk sits.**
  The Nov 24 `local_spotlight` carousel on Long Beach did **133 reach and 6 engagements** against a
  25-reach median for the week's other feed items, and `track:local_spotlight` has the highest
  engagements-per-item of any track (**0.9, n=7**). **n=7 is thin — a direction, not a finding.**
  The same post is the week's one compliance defect (below): **places, not people** is what
  separates the version that works from the version that cannot run.
- **⚠ NEW: stories earned exactly nothing.** 14 rows, **438 reach, 0 engagements, 0 saves, 0
  shares** — the whole week. The Nov 27 stop list had already cut five story templates; this week
  says the four it left are not converting either. **A story is where a requirement goes to survive
  a slot collision, not where it goes to work.**
- **Agent attraction is the weakest thing the bot makes, and the sample is now real.**
  `template:spotlight` **n=20 at 0.1%**, `track:agent_attraction` **n=33 at 0.2%** — below the 1.6%
  Instagram average and below every other template and track with n≥20. Two a week is Memo's own
  Oct 28 instruction and Mentor does not overrule it, but **it is his call with the number in
  front of him.**
- **🟢 A clean publishing week — nothing missed, and the 7–10pm slot is gone.** The carousels carry
  explicit times and the only auto-timed feed items left are reels. **`post_hours` still starts at
  19**, so a fallback `p1` written for a missing `c3` is the one way back into that window.
- **⚠ NEW: `c3` publishes about 70 minutes late, every day.** Nov 27 and Nov 28 both: scheduled
  **17:05**, posted **18:15–18:16**, while `c1` (07:05 → 07:15) and `c2` (12:05 → 12:16) land on
  time — the publisher has no run in the 17:00 hour. `best_times.json` reads IG hour 17 at
  **1.10–1.12×** and hour 18 at **0.78–0.86×**, so the slip costs that carousel its strong hour.
  **Cron is Memo's — only he can fix it. Tell him.**
- **🔴 The week's one compliance defect came in through a carousel, and no sweep can see them.**
  The rendered-field sweep found nothing wrong in any of Scribe's items (**fifth clean week** on
  dated figures; every legal/tax/lending story carried its qualifier in `subhead`) — because it
  only reads `design:` fields. **Carousel graphic text is a Canva JPG and carousel captions come
  from another task: three of five feed items a day sit outside every automated check.** That is
  how the Nov 24 steering caption (§5) shipped. New standing sweep: §7 rule 12.
- **🟢 The fetch wall is per-site, not global.** Nov 28: `irs.gov`, `consumerfinance.gov` and
  `www.freddiemac.com/pmms` returned 200; `fhfa.gov`, `dre.ca.gov` and the leginfo code TOC did
  not, and leginfo's bill search is a form the fetch tool cannot submit. **Try the ⚠ fetch.** For
  PMMS, `freddiemac.com/pmms` now goes first, then `gcs-web`, then `globenewswire.com`.
- **⚠⚠ FHFA 2027 conforming loan limits: announced, blocked fourteen runs, published zero times** —
  the highest-value blocked number in the repo. **Needs Memo to approve a fetch of `fhfa.gov`, or
  to paste FHFA's release text into the repo.**
- **`ca_cities.json`, regenerated Nov 22, carries Realtor.com through Oct 2026, ZHVI/ZORI through
  Oct 31, ACS 2020–2024 and the C.A.R. October county table** — five no-fetch `stat` rows a week.
  **Never build a row on the owner/renter split** (tenure edges toward who lives where, §5 wins),
  and `redfin` is `null` for every service city, so no sale-to-list figure exists.
- **Format stays unmeasured** — posts 0.91, reels 0.46, stories 0.00 per item this week, a third
  different ordering in three weeks on single-digit samples. The feed shape follows the carousel
  cadence and the stop list, not an engagement reading. **And no track, template or theme finding
  beyond the carousels — Mentor must not invent one.** 194 rows sit in `track:untagged` (Memo's own
  camera posts), which is why the recurring "write an extra Untagged piece" directive is an
  artifact.
- **Standing false positives, so they stop being re-reported:** the "REAL ESTATE 101" / "INVESTOR
  101" kicker trips a bare-number grep, and `posts.csv` truncates captions at 140 chars so "no DRE
  footer" is an artifact (`common.py:120` appends it, `render.py:886` draws it).


## 7. Standing rules for Mentor

1. **Never plan a topic without `python -m bot.seen`** — fallbacks included. His real history is
   ~200 posts back to May 2026 in `data/posts.csv`, which predates this bot. **Run `--plan` clean
   before pushing**; it only reads `p`/`r` rows, so story topics need a hand-run. Feed it a full
   topic sentence: a bare headline under-matches, a long one over-matches on place names (the
   four-county phrasing flags 53–57% against unrelated rows).
2. **Balance the week across the audiences in §3** — not five buyer posts in a row. Inheritors,
   investors and the sphere keep getting one slot; give them two or more, say in the row when a
   piece exists only because an audience needs it, and put the audience ledger in the plan.
3. **The day's shape is the carousel cadence (Memo, Nov 25–26, 2026):** `c1` 07:05, `c2` 12:05,
   `c3` 17:05 from the Canva task, then **`r1`, `r2`, `s1`, `s2` from Scribe and nothing else.**
   Mentor plans the four Scribe rows and **reads the day's carousels first so the reels don't
   repeat them.** If carousels are missing, the brief's fallback applies (`p2`→`c1`, `r3`→`c2`,
   `p1`→`c3`) — say so in the report.
4. **CONTENT_BRIEF's Nov 27 stop list overrides the template rotation.** Stories: only `quiz`,
   `tip`, `quote`, `explainer` (and `explainer` only with a DM keyword CTA). Reels: no `checklist`,
   `explainer` or `compare`; prefer `meme`, `myth`, `spotlight`, `stat`, `process`, `tip`. **Say
   "Stop list applied" in the report.** A directive asking for a banned template is skipped and
   noted, not obeyed.
5. **Humor is one slot a week, Saturday, in a reel slot; `quote` is one a week, on a story.** Both
   registers stay in the mix per §2 but stop outbidding the educational floor. **Saturday's humor
   reel never yields.**
6. **The fresh-rate piece goes on SATURDAY.** PMMS normally prints Thursday and Scribe writes two
   days ahead, so Saturday's queue is written after it. **Never state the release day**; use the
   as-of date the release carries. If the print has not advanced, **do not rerun the number** —
   swap in a banked topic. `freddiemac.com/pmms` first, then `gcs-web`, then `globenewswire.com`.
7. **Memo's format ask (Oct 28, 2026): "more tips, education, process, questionnaire and CTA", in
   a more luxury design.** Every day: one `process`, one questionnaire, one education piece, a
   clear next step on everything, and the weekly 15-minute-call offer as `cta_sub` on a
   client-facing piece — **Thursday, unless Thursday is a holiday, then name the day it moves to.**
   Name the template in the angle column. Under the stop list `process` and `stat` can only ride a
   reel and the questionnaire can only ride a story, so **plan the questionnaire on `s1` as a
   `quiz` and the education piece on `s2`.** When a directive bans a template, meet the ask another
   way (`quiz` for `checklist`, `cta_sub` for `cta`); never drop the requirement.
8. **Agent attraction = a Spotlight series (Memo, Oct 28, 2026):** `template: spotlight`, one
   subject per post, **two a week, Wednesday and Sunday, in a reel slot.** Rotate CONTENT_BRIEF's
   list, no repeat within 30 days (`spotlight-log.csv`), every Epique fact from an official source
   read the same day. **Keep at least one Memo-own-cadence subject planned, not just benched** —
   the series stalled Nov 18 when no page loaded. A subject touching a protected class (the Epique
   Asian Network) stays benched until Memo says otherwise.
9. **One source-dependent item a day, maximum.** Give that slot to whatever has a hard same-day
   rule, mark it ⚠, and **name the no-fetch fallback in the row — and check the fallback with
   `bot.seen` too**, because a burned fallback is no fallback. Everything else must be writable
   with the wall up. **Then name the yielding row yourself, in the day heading:** four daily
   requirements do not fit two reels and two stories, and if Mentor doesn't choose, Scribe applies
   the brief's precedence list, which cuts humor and the Spotlight.
10. **Plan Tue–Sun, not Mon–Sat.** Scribe's 7:47pm PT run writes the queue for **two days later**,
   so a Mon–Sat plan starves it two nights a week and Monday is already written by Sunday's run.
11. **Check that Scribe actually ran, every run.** Compare the newest `knowledge/market-notes/`
   file and the latest queue commit against today's date, and check `status:` in the last seven
   days' queue YAML for anything not `posted`. A missing night or a missed item belongs in the
   first line of the report. **Check scheduled-vs-posted times too, not just the state** — that is
   how the `c3` 70-minute slip was found; a late post still reads `posted`.
12. **⚠ NEW Nov 29, 2026 — sweep the carousels by hand, every run.** Three of five feed items a day
   come from the Canva task: the graphic text is a JPG no grep can read and the captions live
   outside Scribe's `design:` fields, so **the rendered-field sweep does not cover them.** Read
   every carousel caption of the last seven days against §5 and grep them for Fair Housing proxies
   — *lifestyle, fit, right for you, attracts a different buyer, character, safe, quiet, family,
   school, exclusive, up-and-coming.* **That sweep caught the Nov 24 Long Beach post; nothing
   automated did.** Check the CTA keyword is one the engagement bot answers, and spot-read one
   carousel's last slide for the DRE and Equal Housing identification.
13. **When the data contradicts this playbook, the data wins** — and update this file to say so.
