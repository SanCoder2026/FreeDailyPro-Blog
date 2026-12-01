Sent: 2026-12-01 03:41 ET

# Rerun after the pool resets (FDP-150) 2026-12-01 03:40 ET

| what | why | how |
|---|---|---|
| Real Mileage CSV (R1/SPEC) | refused at 03:04/03:12 after the PDF + Expenses CSV used the 2 uses | `MODE=real CASES=R1 FORMATS=milecsv node scripts/px150-live.js` |
| Real PDFs for S50/S200/LONG | sim only; check the mark line on every page of a multi-page report | `MODE=real CASES=S50 FORMATS=pdf …` |
| Back up and Save profile with uses left | is each charged? (locked at 0) | `px150-side.js` with uses left |
| Word after the fix | F1 | `node scripts/px150-word.js` without the patch |
