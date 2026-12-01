Sent: 2026-12-01 11:57 ET

# F1 · P1 · Price, size and payment figures misread, wrong numbers printed on the flyer · 2026-12-01 11:56 ET

**Where:** every number box goes through one reader that deletes everything except digits, "." and "-" and then reads the first number (`docKit` `n`: `parseFloat(text.replace(/[^0-9.\-]/g,""))`). The price is then printed as dollars, and the flyer computes "$ per sq ft" and the monthly payment from it.

**Verified:** sim-module (the site's own flyer builder on 17 input sets, `live/sim/`), on the real page (dom: the price hint and on-page payment), and recomputed independently (`analysis/independent-check.json`).

| typed (field) | page hint / flyer prints | what the person meant | effect |
|---|---|---|---|
| Price `€495.000` | "Shown as $495"; flyer **$495** | €495,000 | price wrong by ×1000; currency changed to $ |
| Price `495.000,00 €` | **$495** | €495,000 | same |
| Price `$1.2M` | "Shown as $1.20"; flyer **$1.20**, "$1 per sq ft", payment **$0.01/month** | $1,200,000 | shorthand read as $1.20 |
| Price `£650,000` | **$650,000** | £650,000 | pounds printed as dollars |
| Price `49,99` (decimal comma) | "Shown as $4,999" | — | ×100 |
| Price `1e9` | **$19**, payment $0.10 | — | the "e" is deleted |
| Sq ft `2.400` (EU thousands) | flyer "**2.4** Sq ft" | 2,400 | size wrong by ×1000 |
| Sq ft `185,5 m²` | "1,855 Sq ft", no $/sq ft | 185.5 m² ≈ 1,997 sq ft | metres read as feet, comma dropped |
| Sq ft `2.4k sq ft` | "2.4 Sq ft" | 2,400 | |
| Rate `6,5` | payment uses **65%** ("65% rate" printed) | 6.5% | payment wrong |
| Status **For rent**, price $2,400, payment ticked | flyer: "$2,400 / month" **and** "Est. payment $12.14 per month (principal and interest only; 20% down…)" | no mortgage on a rental | a loan payment on the monthly rent |
| Rate left empty, payment ticked | "Est. payment $1,444.22 per month (…0% rate…)" | no estimate | the page promises "Enter the price and interest rate to see the estimate", but a 0% figure is shown and printed |
| Price `$450,000 - $475,000` | $450,000 | a range | second number dropped silently |
| Beds `-3`, Lot `-0.25 acre`, Year `20O5`, Baths `2.5.5` | printed as typed | — | no checks (P3) |

**Correct when typed the US way:** $649,900 / 2,350 sq ft → $277 per sq ft; 20% down, 6.5%, 30 years → $3,286.25 a month. The site matches the independent formula to the cent on every US case (`indep161.py`).

**Mitigation that exists:** the page shows "Shown as $495" under the price box. It does not warn, and the flyer does not show it.

**Why P1:** the brief sets a wrong price, size or monthly-payment figure on a flyer handed to buyers as P1. "$495" for a €495,000 home and "$1.20" for $1.2M are printed in 26 pt in the banner.

**Fix (Intent / Outcome):** read the number the way the person typed it, or refuse it:
- decimal comma and dot thousands (or a locale choice);
- a currency choice that is printed (or refuse €, £, ¥, ₹ when the flyer prints $);
- K/M shorthand, or a clear "not understood" message;
- ranges refused or printed as typed;
- payment box hidden for "For rent", and no estimate until a rate is entered;
- the misread value shown as a warning, not only a grey hint.
