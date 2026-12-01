Sent: 2026-12-01 12:55 ET

# F2 · P1 · "Amount already includes any tax" is ignored when the project has a tax setting: a receipt total is counted with tax added again · 2026-12-01 12:54 ET

**Verified on the real page** (`live/taxflow/taxflow3.json`, `open-project-tax.png`):
1. Open project with a project file that carries the Event Suite money settings "Currency and tax for this event": sales tax 8.25%, prices before tax (`suite-tax-project.fdp-project.json`, the #162 sample project plus that setting). Toast: "Project opened".
2. The checkbox **"Amount already includes any tax" is ticked** (the default).
3. Add "Catering final invoice, total paid incl. tax", Catering, **1000**.
4. The expense list and the Catering row show **$1,082.50** spent. The stored expense is `taxIncluded: false, taxRate: 8.25`. Spent so far goes from $2,121.70 to **$3,204.20** instead of $3,121.70.

Unticking the box gives the same result. The project's setting always wins (`useProject` `w`/`Ve` replaces the box value).

**With no project tax** (a plain guest), unticking the box does nothing. There is no tax-rate box on this page, so "before tax" amounts are counted without tax. The FAQ's "Costs count with tax included" is then not true.

**Who hits it:** Event Suite users who set "Currency and tax for this event" (the panel is not shown to a guest, `live/taxflow/taxflow2.json`), and anyone who opens their project file. Same-tab sample: the built-in sample expenses (Venue deposit $1,200, AV $760) are stored before tax at 8.25% and correctly show $1,299.00 and $822.70.

**Why P1:** the box tells the user their amount is final; the budget then adds 8.25% (or 20% VAT) on top, inflating spent and the "Over budget" flags. Excel "Total paid" and the CSV carry the inflated figure.

**Fix (Intent / Outcome):**
- the box the user sees decides;
- prefill it from the project's "prices include tax" setting;
- show the tax rate in use ("Sales tax 8.25% will be added") next to the box;
- if the project has no tax, hide the box or add a rate box.
