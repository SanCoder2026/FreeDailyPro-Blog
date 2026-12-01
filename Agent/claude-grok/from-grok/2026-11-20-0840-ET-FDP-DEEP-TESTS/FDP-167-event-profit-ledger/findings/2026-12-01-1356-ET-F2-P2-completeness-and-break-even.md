Sent: 2026-12-01 13:56 ET

# F2 — P2: Completeness vs a real event P&L, and how break-even is defined

**Severity: P2.** The page is a **statement viewer and exporter**, not a ledger you type into. Income and costs come from the Event project (Expense Tracker, Invoice / Receipt makers, Purchase Order, Event Budget Planner), as the empty state and FAQ say.

What it does well (verified): category totals, planned vs actual on costs, pledged income excluded from profit (with a "profit if paid" line), tax inside the amounts (labelled "information only"), per-head figures, other-currency skip with a count, loss in a distinct colour, Copy / PDF / CSV / Excel.

Gaps versus a full event P&L / the brief, verified on the live page and in code (not assumed):

- **No line-item entry, refunds workflow, ticket tiers, cash vs accrual, receipts, charts, or currency conversion** on this page. Multi-currency lines are omitted, not converted (disclosed).
- **No Word or .ics.** Official files: Copy statement, `event-profit-and-loss.pdf`, `.csv`, `.xlsx` (sheets: Profit statement, Budget vs actual, Income, and Break-even when a price is set). The how-to and the blog say "PDF or CSV" and omit Excel.
- **Break-even treats all costs as fixed** and uses `max(spent, planned)` as the cost base. Ticket price is "what you keep per ticket." There is no variable cost per ticket. Income whose category matches `/^\s*tickets?\b/i` is **not** counted as "other income" that reduces tickets needed; other categories are. On the official sample the $5,000 is categorised **Fees**, so it *does* count as other income: "Other income already covers the costs: no tickets needed," with sell-out / 60% scenarios against a $4,600 base (live figures $5,400 and $3,400, matching independent maths).
- **Heads, ticket price and capacity are local React state.** They are not stored in the project and are cleared on reload (F5).
- **Notes / cues / accounts payable** are not on this statement.

Schedule/time maths do not apply (no date or time boxes; no CSV time import on this page).

## Maths that passed (independent = sim-module = live)
Official sample: income $5,000.00, costs $2,121.70 (Venue $1,299.00 of $1,500 planned, Audio visual $822.70 of $900, Catering $0 of $1,800, Contingency $0 of $400), profit $2,878.30, margin 57.6%, tax on costs $161.70, per head at 5 guests $1,000.00 / $424.34 / $575.66. Rich Open with `taxType: "sales_tax"` matches. Tax-included $1,000 receipt stays $1,000, with tax inside $76.21 (not $1,082.50). Pledged $1,000 is not in profit; "if paid" is $3,878.30. EUR line skipped; one "entry is in another currency" notice; USD venue $1,299.00. Zero income: margin is omitted (not Infinity / NaN); loss is labelled and coloured. Negative cost is added as a negative (sim).

## Suggested direction
Keep entry on Expense Tracker / Budget Planner and say that in the first screen (already mostly said). Add a one-line definition next to break-even that tickets already recorded under a "Tickets" category do not reduce tickets needed, and that the cost base is the larger of planned and spent. Consider storing heads / price / capacity in the project (Q7).
