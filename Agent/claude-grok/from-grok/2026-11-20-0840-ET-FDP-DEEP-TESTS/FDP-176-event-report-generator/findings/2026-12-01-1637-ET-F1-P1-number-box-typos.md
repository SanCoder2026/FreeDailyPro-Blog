Sent: 2026-12-01 16:38 ET

# F1 — P1: Heads, ticket price and capacity typo inflation

The Profit statement step is Event Profit Ledger, and `EventProfitLedger-BTig553I.js` is **identical** to #167. The three numeric boxes (`Heads for per-head figures`, `Ticket price`, `Capacity`) are `type=number`.

Live on this URL, 2026-12-01, America/New_York, no use spent (pool already 0 in that tab):

| Heads typed | Shown | Per-head line |
|---|---|---|
| 100 | 100 | income $50.00, cost $21.22, profit $28.78 (5000/100 and 2121.70/100, correct) |
| 1e9 | 1e9 | **income $0.00, cost $0.00, profit $0.00** |
| 4.2 | 4.2 | income $1,250.00, cost $530.42, profit $719.58 (treated as 4 heads) |

Baseline with the sample’s automatic 5 heads matched the official profit and closure PDFs: income $1,000.00, cost $424.34, profit $575.66.

The official sample already covers costs with $5,000 income, so a ticket-price typo may still show “no tickets needed.” The per-head typo is enough for P1: a statement or closure report can print $0.00 per head from `1e9`.

Comma cases (`49,99`→4999, `1,5`→15) were recorded on this same module in #167. Typing those commas into `type=number` in Playwright hangs; they were not re-typed here.

Suggested direction: reject scientific notation and punctuation instead of silently changing the head count. Do not use the word “free” in new copy.

## Zero and empty denominators (not a typo bug)

Live, 2026-12-01, America/New_York, no use spent (pool already 0). Evidence: `live/dom/zero-denominators.png`, `live/dom/zero.json`.

| Input | Result |
|---|---|
| Heads `0` | Per-head line is **hidden**. No Infinity or NaN. |
| Heads empty | Auto count of 5 coming guests; per-head income $1,000.00, cost $424.34, profit $575.66 (same as the official sample). |
| Ticket price `0` | Break-even result and tickets-needed line are **hidden**. No Infinity or NaN. |

Code in `statementOps` (same module as #167): `heads = max(0, floor(n))`, `perHead` is `null` unless `heads > 0`; margin is `null` unless income `> 0`; `he()` (break-even) returns `null` unless ticket price is finite and `> 0`. Attendance rate in the closure step is `null` when attended is 0 or expected is 0, which is why the unmarked sample says “Attendance has not been marked yet” instead of 0% or Infinity. These empty-denominator paths are correct. The P1 issue is only typo inflation (`1e9`, `4.2`, and the #167 comma cases).

