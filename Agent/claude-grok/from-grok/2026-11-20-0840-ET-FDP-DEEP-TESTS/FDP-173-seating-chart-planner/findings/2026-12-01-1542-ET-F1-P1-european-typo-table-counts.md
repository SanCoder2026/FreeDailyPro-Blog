Sent: 2026-12-01 15:43 ET

# F1 — European and typo values become the wrong table or seat count (P1)

**Result:** reproduced (live, DOM2 React-aware typing). Same class as #163–#169 typo totals and #168 digit-strip.

The Tables and Seats boxes are `type=number`. The live clamp in code is `Y(n, default, lo, hi) = min(hi, max(lo, floor(Number(n))))`, else the default: tables default 10, min 0, max 200; seats default 8, min 1, max 50. That clamp stops `1e9` from creating a huge number of cards (200 tables, page still responds). It does not stop European grouping or comma decimals from becoming the wrong count, and it allows 0 tables.

Observed after typing and blur (tiles and table cards follow the parsed count; the box often keeps the typo or the stripped digits):

| Typed in Tables | Box | Tables shown | Free seats (seats=8) |
|---|---|---|---|
| 4.200 | 4.200 | 4 | 32 |
| 7.5 | 7.5 | 7 | 56 |
| 1,5 | 15 | 15 | 120 |
| 49,99 | 4999 | 200 (clamp) | 1600 |
| 1e9 | 1e9 | 200 | 1600 |
| 201 | 201 | 200 | 1600 |
| -3 | -3 | 0 | 0 |
| 0 | 0 | 0 | 0 |

Seats: `4.200` → 4 (40 free with 10 tables); `7.5` → 7; `1e9` and `49,99` → 50 (500 free); `0` and `-3` clamp to 1 seat (10 free) **while the box still shows 0 or -3**.

`1,5` (a European 1.5) becomes **15 tables**. `49,99` (a European 49.99) becomes 4999, then 200 tables. `4.200` (a European 4,200) becomes 4 tables. `-3` / `0` produce **0 tables and 0 free seats**, after which auto-seat reports a table of 0 and seats no one.

A wrong table count or free-seat total handed to a venue or caterer is P1. Huge typo values did not freeze the page because of the 200 cap.

**Fix:** reject or confirm values that are not plain integers in the allowed range; do not strip commas into a larger integer; do not apply 0 tables without an explicit empty state; keep showing the clamped seat value (1), not the typo (`0` / `-3`).
