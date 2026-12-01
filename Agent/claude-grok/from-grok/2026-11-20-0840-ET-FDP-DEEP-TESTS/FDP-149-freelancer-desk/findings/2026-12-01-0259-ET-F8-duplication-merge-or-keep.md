Sent: 2026-12-01 03:00 ET

# F8 · Duplication and overlap: keep or merge

| other product | overlap | reasoning |
|---|---|---|
| Invoice Generator (Premium) | the Desk logs invoices; the Invoice Generator makes them | **keep both**, but link them: add "Log to Freelancer Desk" on the maker; it currently links the Desk only from "Workflow Products" cards |
| Quote Generator #147, Proposal Builder, Contract Templates, NDA, PO #146, Receipt Maker #148 | ledger kinds for each, link-outs only | keep; the same "log to desk" hook |
| Timesheet #144 | none, which is a gap | add hours → invoice lines to justify the price |
| Pay Stub #145 | none | n/a (employer tool; belongs to HR Desk) |
| Expense Tracker | expenses and mileage use the same `expenseReport` module and rate table | **overlap**: Desk subscribers get it inside; keep Expense Tracker for non-subscribers |
| HR Desk, Landlord Desk (Workflow, $29.99) | the same desk framework: roster or tenants + ledger + packet ZIP + log | **keep separate products** (different users), but share fixes: F1 (CSV negatives) and F2 (simplePdf clipping) are probably in all three. Retest them |
| Document Operations Desk | packet + audit-log framework | keep; different job |
| Event Suite, Seller Studio | little overlap (different jobs; the shared ProjectBar ledger seen in #148 is not used by this Desk) | keep |
| Business Profile | the client list lives in both | fine. One client list is good, but say on the page that clients sent to the Profile stay in this browser |

**Merge candidates for the owner:**
- a bundle of "Freelancer Desk + Premium makers";
- or fold Freelancer, Landlord and HR Desks under one "Business Desks" plan.

Questions for the owner are in Q-owner-questions.md.
