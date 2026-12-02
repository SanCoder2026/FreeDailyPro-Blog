Sent: 2026-12-01 19:56 ET

# F8 — P2 — A tax rate of 0 is treated as missing; 1-cent lines can show $0.00 tax

## What

`taxSummaryOps` sets `rate = null` and groups the line as “No tax” when `taxType === "none" || !taxRate`. In JavaScript, `!0` is true, so an explicit `taxRate` of 0 is treated the same as a blank rate.

Live, a cost described “Rate 0” with `taxType: sales_tax` and `taxRate: 0` was listed under “2 entries are marked taxed but have no rate… Rate 0, Missing vat” and bundled into the No tax $300.00 row with the genuinely missing-rate line.

A $0.01 tax-exclusive line at 20% has gross `round(0.012) = 0.01` and tax `0.00` (the tax vanishes). Two such lines appeared as Sales tax 20% net $0.02, tax $0.00, gross $0.02. That is consistent IEEE / `Math.round` two-decimal rounding, but it is a shortfall on very small lines.

Checked larger lines (sample 8.25%, blog 20% VAT, $100 at 8% inclusive and exclusive, 8.875% on $10 and $19.99, a −$50 refund) tied (net + tax = gross) under the same helper.

This page has no amount box of its own. Typo inflation of `49,99` / `4.200` / `1e9` would have to come from the ledger / receipt tools (R4). On a patched project, a 7.25% residual row of net $73.19 appeared among those typo amounts; it did not look like a 1e9-scale inflation. `Number("49,99")` is NaN; `Number("4.200")` is 4.2; `Number("1e9")` is 1e9 if it were used raw.

## Why it matters

Zero-rated VAT / GST is a real tax treatment. Grouping it as “No tax” and flagging it as “no rate” can under-inform an accountant. Penny rounding to zero tax is a smaller, disclosed-style arithmetic limit.

## Suggested fix

Treat a numeric `taxRate` of 0 as a real 0% row (“Sales tax 0%” / “VAT 0%”), and reserve the missing-rate notice for a blank or non-numeric rate. Keep two-decimal `Math.round` but consider a short FAQ line that very small exclusive amounts can show $0.00 tax. Do not use the word “free” in any new visible copy.

## Evidence

Live edge matrix in `live/follow/edge-main.txt` and `follow.json` (`edge-usd`). `taxSummaryOps-C5iqSF3g.js` (`!t.taxRate`). `analysis/math193-out.txt` (`0.01 exclusive 20%`).
