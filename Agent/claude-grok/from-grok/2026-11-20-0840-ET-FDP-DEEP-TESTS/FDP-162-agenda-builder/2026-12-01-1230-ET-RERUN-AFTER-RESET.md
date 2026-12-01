Sent: 2026-12-01 12:31 ET

# Rerun after the Professional pool resets · 2026-12-01 12:30 ET

**Not needed for the core charging rows.** The pool gave a fresh guest 10 uses at 12:20:50 ET and again at 12:29:32 ET, and the real rows were run then (`live/charge/charge.json`, `live/real2/real2.json`).

| # | step | result (real) |
|---|---|---|
| R1 | strip on load | "10 remaining today" (after 15 and 8 guests at 0) |
| R2 | Download (typed programme) | 10 → 9; `programme.pdf`, 1 page, badge; F1 times printed |
| R3 | mark | badge bottom right on all 6 PDFs |
| R4 | same Download again | 9 → 8 (charged again) |
| R5 | edit title, Download | 8 → 7 |
| R6 | real PDF text | 01:30 rows first (F1), same as preview and sim |
| R7 | Save project with uses | 7 → 6; `Sample-offsite.fdp-project.json` |
| R8 | 2-day sample Download | 1 page, two day headings |
| R9 | Download at 0 | cap dialog; no file (dom, 12:00) |
| R10 | Ctrl+P after | web page with the unmarked preview |
| R11 | 3 pages + long footer | badge over "ext 12" and "n / 3" on every page |

**Optional, if the owner wants it:** check that another Professional tool shows the shared count drop after these uses (`TRIES=60 node scripts/px162-charge.js` style loop on a sibling tool).
