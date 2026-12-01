Sent: 2026-12-01 12:55 ET

# Rerun after the Professional pool resets · 2026-12-01 12:54 ET

**Not needed.** The pool gave a fresh guest 10 uses at 12:40:18 ET, and every charging row was run on real files then (`live/charge/charge.json`).

| # | step | result (real) |
|---|---|---|
| R1 | strip on load | "10 remaining today" (after 6 guests at 0) |
| R2 | Download Excel | 10 → 9; `event-budget.xlsx` |
| R3 | same Excel again | 9 (not charged); byte-identical file |
| R4 | Download CSV | 9 → 8; `event-budget.csv` |
| R5 | same CSV again | 8 (not charged) |
| R6 | add an expense, Excel | 8 → 7 |
| R7 | Blank CSV | 7 (not charged); `budget-template.csv` |
| R8 | Save project | 7 → 6; `My-event.fdp-project.json` |
| R9 | mark | none in Excel/CSV (PDF/image only) |
| R10 | Ctrl+P after | the page with the budget table |
| R11 | at 0 | cap dialogs (dom run) |

**Optional:** a real Excel download with the F1 German inputs (it carries the same stored figures, shown on the page).
