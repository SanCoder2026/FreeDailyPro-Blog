Sent: 2026-12-01 02:41 ET

# F4 · P2 · Totals and number entry — 2026-12-01 02:40 ET

| case | typed | result | issue |
|---|---|---|---|
| S4a | tax 500 | $600.00 | not validated |
| S4b / S4c | tax -5 / abc | $100.00, no tax line | silently 0 |
| S2 / S3 | tax "8%" / "19%" | right amount; label "Tax (NaN%)" / "MwSt (NaN%)" | label uses `Number(text)` |
| S21 | qty "1,5", price "1.234,56" typed into number boxes | 15 × 1.23 | browser number boxes drop the comma |
| S3 | 100 × 0.129 | €13.00 (exact €12.90) | price rounded to cents before multiplying (consistent print, different total) |

Yen with "%" is applied correctly here (not the #146 bug).
