Sent: 2026-12-01 04:27 ET

# F10 · Map, privacy and what passed

**Map:**
- **Bundle:** `ExpenseTracker-C_0eSJ3c.js` → budgetOps (tax maths `amount × (1+rate/100)` unless included), useProject (`fdp-project-v1` in **sessionStorage**), ProjectBar (Save/Open project JSON, Try a sample, New project), xlsx (SheetJS), packetPages (PDF), jszip (ZIP), legalClauses `t()` (local date).
- **Entry fields:**
  - Date, Type (Cost/Income), Status (Received/Pledged, for income only), Category (Business 11 / Personal 8 / Event).
  - Amount, Description, Vendor (Client for income), Tax %, "Amount already includes tax".
  - Receipt (image/PDF ≤ 10 MB, memory only), Repeat monthly until.
- **Other controls:** Edit and Delete per row, a Currency menu of 24 codes ("relabels, does not convert": stated ✔), Budget, Month / From / To filters, Delete all my data (confirm ✔).

**P0 privacy: none.**
- **Setup:** markers in description, vendor, amount 87654.32, budget 98765, and a receipt file whose name and contents carry a marker (2.4 KB of marker bytes).
- **Actions:** CSV, Excel, PDF, ZIP and Save project attempted, Keep on, ad scroll.
- **Result:**
  - 179 requests to 24 hosts (ad-tech included), URL, headers and bodies searched: **0 hits**.
  - No request body bigger than 4.5 KB (only ad pings).
  - No cookies and no IndexedDB.
  - The markers sit only in `sessionStorage` (`fdp-project-v1`, `freedailypro-expense-tracker-budget`) and, with Keep on, in `localStorage` (`fdp-keep:v1:expense-tracker:*`).
- **Receipt bytes** are never stored or sent: the keep copy and the project file hold the file name only.
- **Upload code:** `ProjectBar` contains upload code (`uploadUrl`, a live-event share), but none of it ran on this page.
- **Bank/card import:** none exists (the page says "there is no bank import") ✔. The only file inputs are the receipt input and Open project (.json). **N/A.**

**Persistence:**
- Default: the entries stay through a reload of the same tab (sessionStorage), are gone in a new tab or another browser, and a beforeunload prompt appears if unsaved ✔.
- Keep on: they survive a new tab and the next visit in the same browser, but not another browser profile ✔.
- **Deleting:**
  - "Delete everything saved here" removes the device copy and leaves the screen as is ✔.
  - "Delete all my data" clears entries and budget ✔.
- **Exporting your data:** CSV, Excel, PDF, ZIP and the project file.

**Currency:**
- One currency per project. Changing it relabels (stated). There are no rates, so there is no rate source or date to show (N/A).
- Lines in another currency (from an opened project) are listed as "1000 EUR" and left out of the totals, with the alert "1 line is in another currency and not counted in these totals." ✔ (`live/side/currency.json`). An invalid code ("ZZZ") is shown as "ZZZ 5.00" with no crash. But see F6: switching the currency merges them.

**Totals vs independent (Decimal half-up), `analysis/ana151.json`:**
- **Exact matches:** R1 (4 kinds incl. tax-added, tax-included, pledged), SPEC, **500 rows** and **2,000 rows**, for costs, income and net; the category bars and month bars on the page; and the Excel By-month sheet.
- **One mismatch:** TAX is off by 1 cent (the 1.005 line, F1).
- **Budget:** "Over Budget By $23.44" and "$523.44 spent of your $500.00 budget" ✔. The blog's worked November example recomputes to the stated 554.86 / 845.14 / 45.14 ✔.

**Performance:**
- Load with 2,000 rows: 2.2 s.
- Building the CSV, Excel and PDF for 2,000 rows: 0.6–0.7 s each.
- PDF: 53 pages. Excel: 0.9 MB.

**Formula injection:**
- **CSV: escaped** (`'=HYPERLINK…`, `'+cmd…`, `'@SUM…`, `'-2+3`) ✔.
- **Excel:** the same strings are typed text cells and no formula cells were made ✔.
- No P1 from formula injection.

**Other checks that passed:**
- "today" is the local date ✔.
- Repeat from the 31st clamps correctly ✔.
- Negative amounts are refused with a clear message ✔.
