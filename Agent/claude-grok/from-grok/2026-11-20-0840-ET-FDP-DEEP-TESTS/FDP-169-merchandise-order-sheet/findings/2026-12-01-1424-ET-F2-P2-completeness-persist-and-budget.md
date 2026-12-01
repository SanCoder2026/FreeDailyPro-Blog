Sent: 2026-12-01 14:24 ET

# F2 — P2 — Completeness, merch lines not in the project, and the budget button

## What the tool is

Merchandise Quantity and Order Sheet. It sizes an order from a headcount (typed, or empty = 100, or the guest list), a spare %, pack size, minimum order, and an optional size mix (XS–3XL, default 3/14/30/28/17/6/2, scaled if the shares are not 100). Basis is Per person or Fixed number (spare % does not apply to fixed items). Outputs: Copy order, Download PDF, Download CSV, and Add total to my budget. There is no Excel, Word, import, tax, shipping, discount, deposit, SKU, colour, supplier, lead time, due date, ship-to, PO, logo, artwork or approval field. The Limitations section already says setup fees, shipping and tax are not included, and "When not to use it" says it does not place orders or know supplier prices or lead times.

Well-formed maths match the independent check: default 100 people → T-shirt 110 ($880.00) with sizes XS 3 · S 15 · M 33 · L 31 · XL 19 · 2XL 7 · 3XL 2; tote 105 ($262.50); 215 units, $1,142.50, surplus $0. Pack of 12 → 120 shirts, surplus $80.00. Packs per size → 156 shirts, $1,248.00, sizes 12/24/36/36/24/12/12. Fixed banner 50 with MOQ 100 → 100 at $2,000.00. Sample offsite (5 heads from the guest list): 6 shirts $48.00 and 100 totes $250.00, surplus $235.00. Rich project with 3 heads: 4 shirts $32.00 and 100 totes $250.00, surplus $240.00. 0 people or 0 needed → nothing ordered, even if a minimum is set.

## Merch lines are not in the project

Item rows, the size mix and a typed People value live only in React state. Reload in the same tab restored the default T-shirt and tote and cleared a CJK name and a formula name. Save project (code review) writes guests, budgets and the rest of the Event project, not the merch rows. The FAQ says the project "is erased when you close the tab unless you save the project file," which implies that a save would keep this sheet. It would not.

## Add total to my budget

The button is not usage-gated. At 0 remaining it still ran and toasted "Merchandise budget set to $282.00." It upserts a budgets row whose category is Merchandise (same currency), replacing any existing Merchandise planned amount. In the test, planned Merchandise went from $50.00 to $282.00. Venue $4,000.00 and a $500.00 Venue expense were unchanged, so the #163 finance/expense overwrite was **not** reproduced. Event Budget Planner then showed planned $4,282.00 and spent $500.00. Event Profit Ledger showed "Merchandise $0.00 of $282.00 planned" and heads 3. Expense Tracker kept the $500.00 cost.

## Guest list

Empty People uses `profitOps` headcount (confirmed + attended, plus floored plus-ones), the same family as Guest List Tracker #168 "People coming" and Profit Ledger heads. Sizes are not taken from individual guests (the guest list has no size field).
