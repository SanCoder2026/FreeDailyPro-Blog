Sent: 2026-12-01 13:10 ET

# Rerun after the Professional pool resets · 2026-12-01 13:08 ET

**Partly needed.** Copy as text was verified at 13:01:54 ET (10→9). Excel right after that, and the same Excel again, did not take a further use. Before CSV, this guest's usage checks already showed `usageToday: 10` (the shared pool was exhausted mid-run), so Excel-first, CSV, Blank CSV and Save project with uses are not a clean measure. Cap dialogs at 0 were verified in the dom run. F1 (P1) does not depend on these rows.

Script: `TRIES=70 node scripts/px164-charge.js` (or an Excel-first variant). Wait for a guest with 10 uses, add the Wedding timeline for 2027-06-12, then:

| # | step | expected (from this run + code) | check |
|---|---|---|---|
| R1 | strip on load | "10 remaining today" | strip text |
| R2 | Download Excel first | one use? (today: Excel after Copy did not charge) | newLogs; strip |
| R3 | same Excel again | no new use (today: no new use) | newLogs = 0 |
| R4 | Download CSV | one use (per format) | newLogs; `event-checklist.csv` |
| R5 | same CSV again | no new use? | newLogs |
| R6 | add a task, Excel | one further use | newLogs |
| R7 | Blank CSV | a use? (locked at 0 today; uncharged on Event Budget Planner) | newLogs or file |
| R8 | Save project | a use? (locked at 0 today, as #162/#163) | newLogs; file |
| R9 | Copy as text | one use (verified 10→9) | newLogs; clipboard |
| R10 | mark | none in Excel/CSV | file bytes |
| R11 | another Professional tool after these uses | the shared count drops with it | strip text |
