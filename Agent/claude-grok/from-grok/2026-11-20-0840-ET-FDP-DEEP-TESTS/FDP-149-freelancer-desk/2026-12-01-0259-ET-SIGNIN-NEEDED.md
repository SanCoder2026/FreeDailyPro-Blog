Sent: 2026-12-01 03:00 ET

# SIGNIN-NEEDED: Freelancer Desk (unverified, gated) 2026-12-01 02:59 ET

To unlock these you need a signed-in account with the Freelancer Desk plan or its 7-day trial. Guest testing stopped at the sign-in page (`/profile?returnTo=…autoBuy=workflow:freelancer-desk`). Each row is **unverified, gated**. Code-level expectations are noted, but nothing here is claimed as missing or broken on the live Desk.

| # | what to verify | expectation from code | related |
|---|---|---|---|
| 1 | Marker test: type markers in client name, email, address, tax ID, entry number, title, amount, notes, expense, trip; watch all requests, cookies and storage while using every button | no request carries them; only Profile localStorage after "Send clients to Profile" | P0 check |
| 2 | Trial start: does it ask for a card at Stripe? Trial length and "trial until" line | 7-day trial, checkout via Stripe after sign-in | Q7 |
| 3 | Clients tab: add, edit, remove (confirm), Import from Business Profile, Send to Business Profile | toasts "All profile clients are already here." / "Clients sent to your Business Profile…" | F4 |
| 4 | Ledger: add each kind, numbers prefilled from the Profile (INV-001), statuses, Duplicate, Delete (confirm "Mark it Void instead…"), Repeats | the Profile invoice counter bumps on an invoice number | F3 |
| 5 | Amount box with "1.234,56", "1,5", "€50", "-5" | 1.23, 15.00, 0, 0 (clamped) | F3 |
| 6 | Repeats from Jan 31 (monthly) and Mar 31 (quarterly): "Add due repeats" | drift to the 28th / 30th | F3 |
| 7 | After 19:00 ET: default dates, overdue list, "days late" | one day ahead (UTC) | F3 |
| 8 | Record payment: partial, full, over the balance | partial → paid; overpayment silent | F3 |
| 9 | Year-end CSV live download, opened in Excel and Sheets | expense amounts as text `'-59.99` | F1 |
| 10 | Client packet ZIP live: statement PDF with a long name, a long number, a draft; CJK/Arabic client | clipped number, name off the page, draft listed | F2 |
| 11 | Ledger CSV, still-owed CSV, desk-log CSV with formula-like text | escaped with `'` | passes |
| 12 | Save project / Open project; a reload without saving (beforeunload); another browser with the file | the file is the only copy | storage |
| 13 | Whether Save profile inside the Desk costs a Premium use (as in #146) or is covered by the Desk plan | unknown | Q1 |
| 14 | Whether a Desk subscriber can download from Invoice, Quote and Receipt makers without the Premium plan | the gate passes premium:false | Q1 |
| 15 | Desk UI accessibility (axe) and mobile overflow at 320/360/390 | labels present in code | F5 |
| 16 | Manage or cancel (billing portal), "Cancelled. Your plan ends on…" | portal via Stripe | paywall |
| 17 | Receipt entry income in the year-end CSV | not counted | F3 |
