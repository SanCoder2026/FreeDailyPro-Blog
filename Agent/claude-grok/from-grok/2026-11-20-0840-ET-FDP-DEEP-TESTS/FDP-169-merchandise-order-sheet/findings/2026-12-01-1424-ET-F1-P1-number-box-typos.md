Sent: 2026-12-01 14:24 ET

# F1 — P1 — Number-box typos inflate the order totals

Every quantity and money box is `type="number"` and is then read with `Number()` (helper `C`). The browser drops grouping and currency symbols and can turn a typo into a huge finite number. Line totals, Units, Total cost and the surplus tile then follow that number. An order sheet sent to a supplier or printer with those figures is P1.

## People (live, same tab, default items)

`C` feeds heads; heads are then floored. Empty falls back to 100, or to the guest-list headcount (confirmed and attended, plus floor(plus-ones)).

| Typed | Shown | Units | Total cost | What happened |
|---|---|---|---|---|
| 49,99 | 4999 | 10,748 | $57,114.50 | comma dropped; same family as #167 (`49,99`→4999) |
| 1e9 | 1e9 | 2,150,000,000 | $11,425,000,000.00 | scientific notation accepted |
| 1,5 | 15 | 117 | $386.00 | comma dropped; tote minimum 100 still applied |
| 1,000 | 1000 | 2,150 | $11,425.00 | thousands separator dropped |
| 4.200 | 4.200 | 105 | $290.00 | floored to 4 people; tote still 100 by MOQ |
| 7.5 | 7.5 | 108 | $314.00 | floored to 7 |
| 10-20 | (empty) | 215 | $1,142.50 | invalid, fallback 100 |
| abc | (empty) | 215 | $1,142.50 | invalid, fallback 100 |
| -3 | -3 | 0 | $0.00 | warning "People cannot be negative. Using 0." (safe) |
| 0 | 0 | 0 | $0.00 | "With 0 people there is nothing to order for per-person items." (safe) |
| $8 / €8 / 8% | 8 | 109 | $322.00 | symbol dropped, 8 people, tote MOQ 100 |

Independent maths matches each of those totals.

## Quantity and unit cost

The same boxes accept `49,99` as 4999, `1,5` as 15, `4.200` as 4.200. A minus is dropped (`-3` shown as 3), so a negative price or quantity becomes a positive order, not zero. `1e9` on unit cost was stored as 9 in this browser (the `e` was not kept). Quantity 4999 per person with 1,000 people still in the People box produced 5,498,900 T-shirts and a total of $43,993,825.00.

Spare % is clamped to 0–100 after `Number()`, so a typo there at least cannot exceed a 100% spare. Minimum order and pack are floored and are the same `type="number"` family (a typo minimum of 4999 would force a 4,999-unit line).

## Suggested visible copy

People / quantity help: "Enter a whole number of people or units. Figures such as 49,99 or 1e9 are not read as a price or a short range and can change the order total."
