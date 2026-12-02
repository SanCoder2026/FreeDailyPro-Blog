Sent: 2026-12-01 19:56 ET

# F7 — Keep this Premium summary; do not merge it into the Finance tax calculators or #178

## What this tool is

A Premium Application (Event Suite) that groups `data.expenses` by tax type (sales tax, VAT, GST, or none) and rate, for the project currency. It computes gross / tax / net from each line: if `taxIncluded` (or type none / no rate), the amount is treated as gross; otherwise gross is `round(amount × (1 + rate/100))`. Tax is `round(gross − gross / (1 + rate/100))`. Income with status `pledged` is excluded. Missing rates and other-currency lines are listed, not silently dropped. There are no built-in jurisdiction rates; the FAQ and the “what” blurb say it “applies no country’s rules.” Outputs: Copy, PDF, CSV. Disclaimer on the page, Copy and PDF (not on the CSV, F4).

It reads only `project.data.expenses` (Receipt to Expense Sheet / Event Profit Ledger / Profit & Expense Manager). It does not read Vendor Quote Manager quotes, booth, or giveaway records on this page (R5). Tax type/rate must already be on those expense lines; this page has no amount or rate inputs of its own.

`budgetOps-CUSjXK0_.js` (sha256 `d096bba7…`) is byte-identical to the copy used by #178 and #181. `taxSummaryOps-C5iqSF3g.js` (2,228 B, sha256 `8501218b…`) is this summary’s grouping helper.

## Nearby tools (live or sitemap, not assumed)

- Event Profit Ledger / Profit & Expense Manager (#178) is the entry and P&L view of the same expenses. Keep both; this page is the rate-grouped tax hand-off.
- `sales-tax-calculator`, `vat-calculator` and `gst-calculator` are Professional Finance calculators (cluster C26). They are single-amount converters, not an event project summary. Do not merge.
- Invoice generator and receipt maker can stamp a type onto a document (the official blog describes their wording rules). Those parsers are not on this URL (R4).
- No other Event Planning tax-summary slug was found in TEST-ORDER.

## Completeness (live-verified)

Present: income vs cost, type and rate grouping, inclusive / exclusive, pledged exclusion, missing-rate and other-currency notices, any currency via `Intl`, Copy / PDF / CSV, a clear “not tax advice” notice on the page and PDF.

Not present on this page (confirmed absent): built-in jurisdiction rates or thresholds, sales-tax permit / EIN / VAT-number fields, 1099 / 1040 export, multi-currency columns in one table, per-line item names on the summary (it is grouped), automatic pull of #181 quotes.

## Recommendation

Keep the standalone Premium Event Suite summary. Fix the blog’s stage-hire arithmetic (F2), the UTC date (F6), Copy metering vs the blog (F1), and the zero-rate / penny cases (F8). Do not merge it into the Finance tax calculators or #178.
