Sent: 2026-12-06 03:59 ET

Sent: 2026-12-06 03:58 ET (America/New_York)

# FDP-210 reproduce steps

Tool: https://www.freedailypro.com/tool/print-royalty-calculator
Official cites (fetched 6 Dec 2026):
- https://kdp.amazon.com/en_US/help/topic/G201834340
- https://kdp.amazon.com/en_US/help/topic/G201834330

Guest or a fresh profile only. Do not sign in as Admin, do not complete a payment, do not click ads.

## Passing default (US B/W, 300 pages, $14.99)

1. Open the tool. The KDP preset, regular trim, 300 pages and $14.99 are the defaults.
2. Printing cost is $4.60, royalty $4.39, price for $3.00 is $12.67. Screenshot: `evidence/default-300.png`. Firefox matched (`evidence/browser-firefox.png`).
3. Enter upfront costs 450 — “103 copies.” Change trim to Large — cost $6.10, royalty $2.89 (`evidence/large-300.png`).
4. List price 9.98 — rate 50%, royalty $0.39. List price 9.99 — rate 60%, royalty $1.39.

## P1 — table / break-even use the typed list’s rate

1. Set pages 300, list price **12.00** (KDP preset, regular).
2. In the table, the $9.00 row shows **$0.80** and 8.9%. At 50% the same row is −$0.10. Screenshot: `evidence/table-trap-12.png`.
3. Return to $14.99. “Break-even list price” is **$7.67**. 50% × 7.67 − 4.60 ≈ −$0.76. True minimum at 50% is $9.20.
4. The blog section “Two traps in the tool” describes this same $0.80 vs −$0.10 example.

## P1 — stale word-count blog section

1. Open https://www.freedailypro.com/blog/calculate-paperback-print-cost-and-royalty
2. “From word count to cost” still says 80,000 words at default estimator settings give **228 / 256 / 282** pages and KDP costs **$3.74 / $4.07 / $4.38**.
3. Compare with the live Book Page Count Estimator (same defaults): **210 / 234 / 258**. Put 234 into this calculator: cost **$3.81**.

## Copy cap, Save, Ctrl+P

1. On a guest at 0 remaining, with results on screen, click Copy on the result bar — cap dialog, no `usage.log`. `evidence/copy-after.png`.
2. Save on the book-project bar — `book.book.json` downloads, no cap (`official/book.book.json`).
3. Ctrl+P — no cap in this test (`evidence/ctrl-p.png`).

## Retest notes

- Box clock may be UTC; use `TZ=America/New_York date` for prefixes and Sent lines.
- If guests open at 0, record GATED with deviceId and the `usage.check` body. Cap usage hunts at 5 contexts. If a window organically shows remain ≥ 1, take official output there; do not start a new hunt after closing it.
- Do not treat the page-issued `admin.access` batch item as tester use of an admin API.
