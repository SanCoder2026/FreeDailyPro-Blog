Sent: 2026-12-01 17:06 ET

# F1 — P1: Budget planned and profit Heads typo inflation

The Budget step is Event Budget Planner (`EventBudgetPlanner-CMWhq_0t.js` and `budgetOps-CUSjXK0_.js` are **identical** to #163). The Profit statement step is Event Profit Ledger (`EventProfitLedger-BTig553I.js` and `statementOps-BTvqUQyS.js` are **identical** to #167 / #176).

Live on this URL, 2026-12-01, America/New_York, no use spent (pool already 0):

## Profit Heads / ticket price (step 6)

| Input | Result |
|---|---|
| Heads `100` | Per head income $50.00, cost $21.22, profit $28.78 (correct) |
| Heads `1e9` | Shown `1e9`; per head **$0.00 / $0.00 / $0.00** |
| Heads `4.2` | Treated as 4 heads ($1,250 / $530.42 / $719.58) |
| Heads `0` | Per-head line **hidden**. No Infinity or NaN. |
| Heads empty | Auto count of 5 coming guests; $1,000 / $424.34 / $575.66 |
| Ticket price `0` | Break-even **hidden**. No Infinity or NaN. |

Comma cases (`49,99`→4999, `1,5`→15) were recorded on this same ledger module in #167. They were not retyped here (Playwright can hang on commas in `type=number`).

## Budget planned (step 1)

Typing `1e9` into a planned box stores **19** (same stripping as #163). The Planned tile moved from $4,600.00 to **$2,819.00** (19+1,500+900+400). Typing `4.200` stores **4.2**. Zero and empty denominators on remaining/percent (planned 0) did not print Infinity.

A wrong planned total or a $0.00 per-head line on a statement or Excel file handed to a client, sponsor or accountant is P1.

Suggested direction: reject scientific notation and punctuation instead of silently changing the amount. Do not use the word “free” in new copy.
