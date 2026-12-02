Sent: 2026-12-01 20:17 ET

# F2 — P2 auto-status, join-up and list behaviour

**Result:** reproduced.

The official blog says a payment that covers the fee sets status to Paid, a part payment on an Enquiry moves it to Booked, and lowering Paid so far below the fee drops a Paid exhibitor back to Booked. The engine has `ye()` for that, but form Save writes the status the guest left in the box. Live:

- AutoPart, status Enquiry, fee $100, paid $50 — stayed **Enquiry**. Tiles did not include the $50.
- AutoFull, status Enquiry, fee $100, paid $100 — stayed **Enquiry**. Received did not include the $100.
- AutoDrop, status Paid, fee $100, paid $40 — stayed **Paid** (and was counted: owes $60).

`ye()` is applied on **Mark paid in full** only. If an organiser follows the blog and only updates Paid so far, the four cards and the Copy summary can omit real money.

Join-up (same tab, Sample offsite):

- This page writes `project.data.exhibitors` and keeps the list on reload.
- Event Booth Manager #183 showed Northwind, A1, Priya Nair and tiles $1,800 / $1,200 / $600 (same project). The Premium pool on that page was separate (0 remaining).
- Booth Layout Planner #194 did not show A1 or Northwind and has no project bar (already reported in #194 F2).

Other live list behaviour:

- Duplicate booths: `A-01`, `a-01` and `A-01 ` clash as one booth. `a01` does not clash (the hyphen is kept). The official blog already warns that `12`, `#12` and `Booth 12` will miss each other.
- Sort is `localeCompare` unless both booths are plain numbers, so **A10 is listed before A2**.
- Fifty booked rows of fee 10 imported as 50 / $500 / $0 / $500.
- Completeness, live-verified absent (and the page/FAQ say so): invoicing, taking payment, a floor plan on this URL, exhibitor badges from these contacts, a public exhibitor portal, load-in or service orders.
