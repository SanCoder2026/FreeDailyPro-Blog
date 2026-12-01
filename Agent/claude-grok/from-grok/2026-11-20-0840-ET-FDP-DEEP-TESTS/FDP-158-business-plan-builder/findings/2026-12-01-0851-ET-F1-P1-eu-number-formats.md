Sent: 2026-12-01 08:52 ET

# F1 · P1 · European number formats are misread into the lender document, with no warning · 2026-12-01 08:51 ET

**Where:** Numbers section (price, variable cost, fixed costs, units, growth, target profit, start-up and funding rows, the ask).
**Mode:** dom (on-page values) + sim-module (the same parser `gt` from docKit, run in Node) + PDF built by the site's own builder.

**What happens:** every number goes through `parseFloat(String(v).replace(/[^0-9.\-]/g,""))`. Anything that is not a plain US number is silently changed:

| typed | read as | effect |
|---|---|---|
| 49,99 (price, EU) | 4999 | price ×100 |
| 4.200 (fixed costs, EU thousands) | 4.2 | costs ÷1000 |
| 4 200,00 (FR) | 420000 | ×100 |
| 1e9 | 19 | |
| 10-20 | 10 | |
| 15O (letter O) | 15 | |

With price 49,99 and fixed costs 4.200 the page and the PDF say: break-even **1 unit**, month-1 profit **$472,345.80**, year-one revenue **$11,935,462.43**, instead of 134 units, $523.50 and $119,354.63. No warning is shown, and the currency box accepts "€", which invites European typing.

**Why P1:** the brief counts any wrong figure in a lender document as P1. The plan is meant for a bank or investor; a ×100 revenue line damages the applicant's credibility.

**Mitigation present:** the document's assumptions line echoes the parsed values, so a careful reader could spot it: the EU test PDF says "€4.20 fixed costs a month. These are your assumptions, not forecasts." and lists month-1 revenue €749,850.00.

**Fix (suggested):** accept a decimal comma when the value has one comma and no dot (or follow the page locale); refuse values with letters or two signs and show "Check this number" next to the field; show the parsed value under each box ("read as 49.99").

**Related (unvalidated values, P2 within F1):** negative inputs are accepted and printed. Sim set `loss-negative` (price 10, variable 12, fixed −500, units −20, growth −50, ask −5000): the page shows only "Check the price and cost numbers.", yet the document is still built with **negative revenue and a positive profit** (month 1: revenue −$200.00, profit $540.00, cash $20,540.00) and "Seeking $-5000" in the pitch. Fix: refuse negative prices, costs, units and asks at the field.
