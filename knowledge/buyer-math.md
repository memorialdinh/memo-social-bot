# Buyer Math carousels (Memo, Dec 4 2026)

Memo saw another agent's "What $3,500 a month buys you in SoCal" carousel and asked for his own version,
**twice a week**, first one at **$4,000/month**. Made by the "Canva carousels: 3 a day" task.
Write it in Memo's own words and his Canva style (photo of Memo, black/white/gold). Never copy the other
agent's wording, layout or colors.

## When
- TARGET days that fall on **Sunday and Wednesday**: **c3 (17:05)** is the Buyer Math carousel,
  track `buyer_education`. c1 takes the next track in the normal rotation; c2 stays NEW LAW ALERT.
- First one: TARGET **Sun Dec 6, 2026, $4,000/month**.
- Budget rotation after that (continue from the last row of knowledge/buyer-math-log.csv):
  $4,000 → $3,000 → $5,000 → $3,500 → $4,500 → $6,000 → repeat.
- Area: one city per carousel, rotating his service areas (Lakewood, Long Beach, Gardena, Torrance,
  Redondo Beach, El Segundo, Cypress, Cerritos), not repeated within 30 days. Log each one in
  knowledge/buyer-math-log.csv (date, budget, rate, rate_week, city, loan, price_10, price_fha, urls).

## Numbers (never by hand)
1. Rate: today's 30-year fixed from Freddie Mac PMMS (https://www.freddiemac.com/pmms), with its week date.
2. Run `python3 tools/buyer_math.py <budget> <rate>` and use its figures exactly (rounded as printed).
3. FHA: check the price is under that county's HUD FHA limit (https://entp.hud.gov/idapp/html/hicostlook.cfm);
   if not, drop the FHA line.
4. Local price: the city's median sale price from Redfin/Zillow/Realtor.com data page or CAR.org, with month.
   The figure must be from the last 3 months; if no source has one that recent, leave the median comparison
   out of slide 3 (keep the cost add-ons) rather than use an older number.
   Say in plain words what the 10%-down price is close to there (e.g. "below Lakewood's median of $X:
   think condos and townhomes" / "near the median: a typical single-family home"). No made-up listings.
5. Taxes: CA base property tax is 1% of assessed value (CA BOE, Prop 13) plus local voter-approved charges;
   say "add property tax (about 1%+ of the price a year), insurance and any HOA" — no all-in total unless
   computed from sourced figures.

## Slide plan (4 slides)
1. Hook: "WHAT $4,000 A MONTH BUYS YOU" / city name in gold. Subtitle "Buyer math, run backwards".
2. "$4,000 a month, run backwards": loan it supports → price with 10% down → price with 3.5% FHA.
   Source tag "Rate: Freddie Mac PMMS, <week date>". Line: "Principal & interest only. Estimates."
3. "What that buys in <City>": the median comparison in plain words + what adds to the payment
   (property tax ~1%+, insurance, HOA, PMI/MIP). Source tags.
4. "Same $4,000 as rent": rent 5 yrs = $240,000 paid, $0 principal; mortgage 5 yrs = $X principal paid
   (from the script; "appreciation not counted"). CTA "DM me 'RATES' and I'll run your real numbers",
   theprestige.luxe, gold "Book 15 minutes", disclaimer line, "Not a commitment to lend.", "Equal Housing Opportunity."

Never say renting is a waste or that buying is always better; never promise approval, rates or appreciation.
