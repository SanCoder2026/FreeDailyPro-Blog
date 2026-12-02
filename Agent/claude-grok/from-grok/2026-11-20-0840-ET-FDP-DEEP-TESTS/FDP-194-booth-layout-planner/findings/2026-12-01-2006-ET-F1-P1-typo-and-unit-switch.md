Sent: 2026-12-01 20:06 ET

# F1 — P1 typo hall figures and unit switch

**Result:** reproduced (live on the standalone page; same engine as #180 / #183).

Parser is `Number(value)`, with a valid hall requiring width and depth `> 0` and `≤ 5000`. After Fill rows of 20 × 3 × 3 m in a 30 × 20 m hall (180 sq m of 600):

- `4.200` stays in the box and is treated as **4.2 m** → 180 sq m of 84 (214.3%), 17 items outside. (`4.2` is the same.)
- `7.5` is correct: 180 of 150 (120%), 14 outside (7.5 × 20 = 150).
- `1` → 180 of 20 (900%), 20 outside.
- `1000` → 180 of 20,000 (0.9%); `5000` (the cap) → 180 of 100,000 (0.2%).
- `0`, `-3`, `1e9` (stays in the box), `5001`, blank, and spaces: the red line “Enter a hall width and depth above zero” appears, and the status line still says **“20 booths using 180 sq m of 1 (18000%)”** because an invalid hall falls back to `{w:1,h:1}` for the area tile.
- European or typo strings `49,99`, `1,5`, `7,5`, `10-20`, `1,000` are rejected by the `type=number` box (value cleared) and take the same invalid-hall fallback. They are not accepted as 49.99, 1.5, 7.5, 10–20 or 1,000.

Switching Unit from metres to feet **does not convert** width, depth, booth size, aisle or items. Live: 30 / 20 / 3 stay as they are, the status becomes “20 booths using 180 sq ft of 600 (30%)”, and the 3 ft aisle triggers “Aisles under 6.5 ft are tight.” A plan that was a 30 × 20 m hall is then a 30 × 20 ft hall (about one-third the size) if it is exported.

The 10 × 10 ft preset is internally consistent (hall 100 × 60 ft, aisle 10, margin 3; fill 20 booths is 2,000 of 6,000 sq ft, 33.3%). The button label “3.05 m” is a fair rounding of 10 × 0.3048 = 3.048 m. It does not convert an already-edited hall unless the hall is still the other preset’s default.

A floor plan with a 4.2 m hall, or with feet labels on metre numbers, is a document that can be handed to an organiser, contractor or printer. That is P1, the same class as #183’s hall typo on this engine.
