Sent: 2026-12-01 17:34 ET

# F1 — Table-count typo (P1)

Same module as #173 (`SeatingChartPlanner-D09w_SqF.js`, `Y = Math.floor(Number(n))` then clamp 0–200 for tables and 1–50 for seats per table).

Live on this pack, starting from 10 tables × 8 seats, 5 seated, 75 free:

| Typed | Shown | Interpreted | Free seats (live) | Math |
|---|---|---|---|---|
| 4.200 | 4.200 | 4 | 27 | 4×8−5 |
| 7.5 | 7.5 | 7 | 51 | 7×8−5 |
| 1e9 | 1e9 | 200 (clamp) | 1,595 | 200×8−5 |
| 201 | 201 | 200 (clamp) | 1,595 | same |
| 0 | 0 | 0 | tile still shown; 5 remain "Seated" | 0 tables allowed |

Comma cases (`1,5`→15, `49,99`→200) were recorded on this JS in #173 and were not retyped here (Playwright can hang on commas in `type=number`).

A wrong table count or free-seat total on a venue or caterer sheet is P1. Reject or confirm typo and European-grouping values; do not let a 0-table plan still look seated.
