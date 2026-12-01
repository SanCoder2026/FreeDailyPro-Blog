Sent: 2026-12-01 05:09 ET

# F2 (P2): "Copies of each" and "Start at label" strip everything but digits 2026-12-01 05:08 ET

Mode: dom (live page, guest). Both boxes remove every non-digit as you type (`replace(/\D/g,"")`), so a typed decimal or sign silently becomes a different number:

| typed in Copies | box shows | result |
|---|---|---|
| 1,5 | 15 | 2 labels × 15 copies = 30 |
| 2.5 | 25 | 2 labels × 25 copies = 50, 2 sheets |
| 1e3 | 13 | 26 labels |
| -5 | 5 | 10 labels |
| 1.234,56 | 123456 | capped at 500 copies → 1,000 labels, 34 sheets |
| 600 | 600 | silently capped at 500 |
| 0 | 0 | treated as 1 |

| typed in Start at label | box shows | result |
|---|---|---|
| 1,5 | 15 | starts at 15 |
| 1e3 | 13 | starts at 13 |
| -5 | 5 | starts at 5 |
| 31 (5160 has 30) | 31 | silently starts at label 30, rest on sheet 2 |

The count line updates, so an attentive user can catch it, but nothing says the value was changed.

Passes:
- the custom-grid boxes read "63,5" as 63.5;
- they refuse "1.234,56" ("Fill in every measurement with a number"), negatives, zero size, off-page grids and non-whole rows/columns;
- prices read "1.234,56" → 1,234.56 and "1,5" → 1.50, and refuse "1e3" and "-5".

Price detail (P3): "1,234" → 1,234.00 but "1.234" → **1.23** (3-decimal input rounded silently).

Fix: refuse non-whole input with a message ("Type a whole number from 1 to 500"), say when a value is capped, and refuse a start beyond the sheet.
