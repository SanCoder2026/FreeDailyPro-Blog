Sent: 2026-12-01 04:27 ET

# F9 · Duplication: Expense Tracker vs Expense Report and Mileage Log (#150), Freelancer Desk (#149) and the other C33 tools

**What each one is for (live pages, `live/side/siblings.json`):**

| Tool | Job | Engine | Links to Expense Tracker? |
|---|---|---|---|
| **Expense Tracker** (Premium) | An ongoing ledger: costs **and income**, tax %, vendor, 3 category sets, receipts (ZIP), budget, month filter, charts. CSV/Excel/PDF/ZIP | ExpenseTracker + budgetOps + project store | — |
| Expense Report and Mileage Log (#150, Premium) | A one-off **reimbursement claim** for an employer: expenses + dated mileage at IRS rates, advance, approver, PDF/Word/CSV | expenseReport | **No** (and ET does not link to it) |
| Freelancer Desk (#149, Workflow) | Clients, ledger, expenses + mileage, client packet | expenseReport | ET links to it (CTA) ✔ |
| Event Budget Planner (C01/C33, Pro) | Event budget lines vs spend | budgetOps + project store, **shares ET's entries** | not linked from ET |
| Receipt to Expense Sheet (C01/C33, Pro) | Receipt photos to CSV rows | budgetOps + project store | not linked |
| Event Profit & Expense Manager (C01, Premium) | Event budget, receipts, profit statement | (linked from the event tools) | not linked |
| Monthly / Travel Budget Planner, Moving Cost Estimator (C33) | Planning budgets, not logging spend | own code | not linked |

**Overlap:**
- ET and #150 both take dated expense lines with a category and amount and export CSV and PDF.
- ET and Freelancer Desk both keep an expense ledger, with **two different engines** for the same idea.
- Expense Tracker has **no mileage** (confirmed: no mileage code or fields).
- #150 has no income, tax, vendor, budget, receipts, filters or persistence beyond the tab.

**Recommendation: keep both, don't merge, but connect them and share one ledger engine.**
1. **Keep Expense Tracker and Expense Report separate.** They answer different questions: "where is my money going this month?" (ongoing, income and net, budget) and "what does my employer owe me for this trip?" (a one-off document with mileage law and sign-off). Merging would bury the reimbursement form inside a ledger, or add income and budgets to a claim form. Users search for them by different names (title/meta are distinct; no keyword cannibalisation seen).
2. **Add a hand-off both ways:**
   - On Expense Tracker: "Claim these back: make a reimbursement report from this month's costs." It would pass the filtered cost lines (date, category, description, amount) to Expense Report; a session hand-off like ET's own `freedailypro-expense-tracker` carry-over key already exists.
   - On Expense Report: "Track all your spending over time → Expense Tracker".
   - Today neither links to the other.
3. **Engines:**
   - Freelancer Desk's expense ledger should reuse Expense Tracker's (project-store) ledger rather than the reimbursement engine, so a paying Workflow customer gets receipts, tax, budget and filters.
   - Share one locale-aware number parser and one Unicode-capable PDF builder across all three (F1, F4).
4. **C33 planners** (monthly, travel, moving): no merge. They are forward budgets, not spend logs. A "log actual spending" link to Expense Tracker would help.
5. **Event tools:** the shared project means Event Budget Planner already sees ET entries, which is good. But ET's sample, default project name ("My event") and pass key come from the event world (F6). Decide whether ET is a business/personal tool that happens to share storage (Q5).
