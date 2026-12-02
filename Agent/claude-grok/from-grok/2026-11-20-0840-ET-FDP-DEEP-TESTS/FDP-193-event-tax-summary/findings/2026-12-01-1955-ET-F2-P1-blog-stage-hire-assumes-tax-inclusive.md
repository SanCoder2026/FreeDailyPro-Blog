Sent: 2026-12-01 19:56 ET

# F2 — P1 — Official blog’s stage-hire “fix” uses tax-inclusive arithmetic; the default is exclusive

## What

`/blog/summarise-event-sales-tax-vat-gst` (28 October 2026) walks a 300-person conference in pounds. The published totals (collected £2,000.00, paid £1,460.00, net £540.00, Stage hire listed as taxed with no rate, €500 left out) all match the live engine and `math193.py` when the project currency is GBP.

The post then says: “Fix the stage hire by adding 20 as its rate, and the paid figure rises by £150 to £1,610.00, while the net drops to £390.00.” That is the tax-inclusive formula on £900 at 20% (`round(900 − 900/1.20) = 150`).

The Sample offsite cost lines, and the patched Stage hire line before the rate is added, have `taxIncluded: false`. Live, adding only the rate 20 (includes-tax still off) raises paid by £180 to £1,640.00 and drops net to £360.00. Ticking includes-tax produces the blog’s £1,610.00 / £390.00. The post never says to tick includes-tax when adding the rate.

A wrong figure in a document that goes to an accountant is P1. Here the engine is internally consistent; the official worked “fix” is the one that does not match the default.

## Why it matters

A planner who follows the blog, types 20 in the rate box, and sends the page to an accountant will not see £1,610.00 unless includes-tax was already on.

## Suggested fix

State the includes-tax assumption in the worked example, or show both results: “If the £900 already includes VAT, paid becomes £1,610.00; if it is exclusive, paid becomes £1,640.00.” Do not use the word “free” in any new visible copy.

## Evidence

`analysis/math193-out.txt`. Live `live/follow/follow.json` rows `blog-300-gbp`, `blog-stage-exclusive`, `blog-stage-inclusive`. Screenshots `live/follow/blog300.png`, `blog-stage-incl.png`.
