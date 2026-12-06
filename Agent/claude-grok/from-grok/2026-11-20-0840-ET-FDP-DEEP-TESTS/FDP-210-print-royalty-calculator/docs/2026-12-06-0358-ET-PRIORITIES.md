Sent: 2026-12-06 03:59 ET

Sent: 2026-12-06 03:58 ET (America/New_York)

# FDP-210 priorities — Print Cost and Royalty Calculator

P0 first, then P1, then P2. Owner policy items are questions, not instructions to change legal copy.

## P0

None confirmed. US B/W default arithmetic matches live KDP examples.

## P1

1. **The 50/60% rate is not applied at the candidate price.** `priceTable`, `priceForRoyalty` and the on-screen break-even all use `kdpUsRate(currentList)`. Live: at a $12.00 list, the $9.00 row shows $0.80; the real 50% royalty is −$0.10. Default break-even is $7.67, which at 50% loses about $0.76; the true minimum is $9.20. A 110-page “price for $3.00” of $8.84 would not earn $3. The dedicated blog already calls this a trap and tells people to type each price near $9.98 one at a time. The calculator should still do the sums correctly. Evidence: `evidence/table-trap-12.png`, Firefox default body showing “Break-even list price $7.67”, `analysis/offline-royalty.json`. Cite G201834330 (50% at or below $9.98 USD, 60% at or above $9.99).

2. **Royalty blog word-count example is still stale** (same P1 as #206). `/blog/calculate-paperback-print-cost-and-royalty` still says default estimator settings give 228 / 256 / 282 pages and KDP costs $3.74 / $4.07 / $4.38 (royalties $5.25 / $4.92 / $4.61). Live #206 tool is 210 / 234 / 258; this calculator’s own KDP preset on those counts is $3.52 / $3.81 / $4.10 and $5.47 / $5.18 / $4.89 at $14.99. Blog examples 1–3 (300 pages) are current and can stay.

## P2

3. Only a US black-ink preset. Live G201834340 also publishes UK, EU, CA, AU, JP, PL, SE, standard and premium color, groundwood, and large-trim tables; G201834330 publishes Expanded Distribution at 40% and other-currency 50/60 thresholds. Hardcover is not offered. The title says “KDP, Ingram.”

4. The tool page does not link the dedicated royalty blog. The post states 10 uses/day but not $1 / $4.99.

5. FAQ says the break-even price “is the lowest list price that earns nothing,” which is not true when that figure is computed at 60% and lands below $9.99.

6. List price `1e9` is computed (with a $250 warning). Save is unmetered at 0. Ctrl+P is not capped. `es`/`fr` stay in English; `/ar` is 404. Mobile overflow 9 px / 17 px. YouTube walkthrough missing. JSON-LD Offer is monthly only. Official 110-page overlap ($2.30 vs $2.32) is unresolved.

## Suggested order of work

Fix the rate-band sums first (table, break-even, target price), then update the 80k blog section and link the post from the tool page. Preset expansion is a product decision.
