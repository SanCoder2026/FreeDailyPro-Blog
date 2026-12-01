Sent: 2026-12-01 03:41 ET

# F9 · Reproduction of the #149 and #146–#148 findings

**#149 Freelancer Desk findings:**

| #149 finding | here | evidence |
|---|---|---|
| CSV amounts written as text (`'-59.99`) | **REPRODUCED only for negatives**: normal amounts are positive numbers, but a negative expense is written `'-20.00` and is still exported (F5) | EDGE CSV |
| European-format numbers | **REPRODUCED, different parser**: "1.234,56" → 1.23, "1,5" → 15, "62,1" mi → 621. "€50" is read **correctly** here (50) | T1, KM |
| "today" = UTC date | **N/A**: no "today" default; new lines take the period start date (or stay blank) | side |
| monthly repeats from the 31st | **N/A**: no repeats | page |
| long names past the margin | **NOT REPRODUCED**: names, purposes and unbroken words wrap in the cell; the footer fits | LONG |
| non-Latin printed as images | **REPRODUCED**: 8 images on SPEC page 1; text not extractable (F8) | SPEC |
| file names losing non-Latin text | **N/A**: fixed names (`expense-report.pdf`), with no user text at all (F8) | all |

Correction to #149: Expense Tracker does **not** share the mileage code. The shared `expenseReport` module (rate table, mileage math) is used by this tool and Freelancer Desk. Expense Tracker has no mileage and takes receipt photos.

**#146–#148 findings:**

| finding | here | evidence |
|---|---|---|
| unvalidated amounts / negatives | **REPRODUCED**: warned but exported; a negative advance is accepted (F5) | EDGE |
| rounding | **REPRODUCED, new form**: half-cent mileage rounding down (F3) | S50 |
| "%%"/NaN labels | **NOT REPRODUCED**: no % fields; no NaN in any PDF | all |
| Save profile / Save project cost, 0-use lock | **Locked at 0: REPRODUCED** (Save profile not clickable; Back up → cap dialog). Cost with uses left: rerun row | side |
| form lost on reload | **NOT REPRODUCED**: sessionStorage keeps it on reload. A new tab or closing loses it (stated) | side |
| sample behaviour | **N/A**: no sample button | page |
| pass-key warning | **N/A**: no project bar | page |
| unlabelled fields | **NOT REPRODUCED** for the form (all aria-labelled), but the per-row labels repeat; the page has 1 label-content mismatch | side, matrix |
| long-list cut-off | **NOT REPRODUCED**: 200 + 200 rows → 18 pages, nothing lost (headers not repeated, F6) | S200 |
| cap dialog mark sentence | **REPRODUCED** | real |
| mobile overflow / /ar 404 | **REPRODUCED** | matrix |
