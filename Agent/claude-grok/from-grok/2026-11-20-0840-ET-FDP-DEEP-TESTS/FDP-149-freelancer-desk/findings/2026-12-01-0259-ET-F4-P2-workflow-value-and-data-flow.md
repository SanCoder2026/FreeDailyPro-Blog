Sent: 2026-12-01 03:00 ET

# F4 · P2 · End-to-end workflow and the "wow" over the separate tools

**What a freelancer does, step by step, and what the Desk does at each step** (code + live page text + blog; Desk UI gated):

| step | Desk | data flow |
|---|---|---|
| clients | client list; import from or send to the Business Profile | ✔ Profile ↔ Desk (localStorage) |
| proposal/quote | ledger row only (proposal, quote); "awaiting reply" list | ✖ typed by hand; the Quote Generator (#147) and Proposal Builder are separate |
| contract/NDA | ledger row only | ✖ |
| time tracking | **none** | ✖ Timesheet (#144) hours can't become invoice lines |
| invoice | ledger row; the number bumps the Profile invoice counter | partly: the next invoice number is shared, the amount is retyped |
| quote → invoice | **none** (the blog suggests linking them in Notes) | ✖ |
| payment | Record payment; partial → paid | ✔ inside the Desk |
| receipt | ledger row only, never income (F3) | ✖ Receipt Maker (#148) is separate |
| reminders | overdue list; no emails or reminders (stated) | n/a |
| expenses/mileage | yes, with the IRS 2026 table, correct | ✔ |
| reports | client packet ZIP, year-end CSV, ledger CSV, log | ✔ (F1, F2 issues) |
| PO (#146), pay stub (#145) | PO is a ledger kind; pay stub not relevant | ✖ |

**Verdict:**
- A careful, honest record-keeper, and the overdue and owed views plus the year-end file are useful.
- But at 3× the Premium monthly price it does not remove any retyping between the makers.
- The gate's context sets `premium:false` for Desk subscribers. If that is how it works live, a subscriber still needs the Premium plan to make the documents the Desk logs (owner question; unverified, gated).

**What would make it a "wow":**
- "Log to Desk" from the Invoice, Quote, Receipt and PO makers (number, client, amount, due date);
- Quote → Invoice in one click;
- Timesheet hours → invoice lines;
- the Premium makers included in the Desk plan.
