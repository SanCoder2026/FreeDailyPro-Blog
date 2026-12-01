Sent: 2026-12-01 01:43 ET

# F2 · P2 · Totals silently wrong or unchecked — 2026-12-01 01:42 ET

All values are page Total (*dom*) = *sim-patched* PDF, against scripts/ana146.py.

| case | typed | tool | correct / expected | cause (code: tradeDoc `L`) |
|---|---|---|---|---|
| S2 | JPY, discount `10%`, tax `8%`, ship `1,000`; 3 × 1234 + 2 × 999.5 | ¥6,701 (no discount or tax line) | ¥6,541 | 0-decimal currencies read discount/tax/shipping with `Number(s.replace(/,/g,""))`: "10%" → NaN → 0. Other currencies use invoiceCalc, which strips "%". |
| S17 | qty `1,5`, price `1.234,56`, ship `1.000,50` | $1,852.84 (ship $1.00) | ship 1,000.50 → $2,852.34 | shipping uses the same comma-strip reader: "1.000,50" → 1.0005 |
| S4a | tax `500` | $600.00 | block (as discount over 100 is) | tax not validated |
| S4b | tax `-5`, ship `-20` | $100.00, no tax/shipping line | message | clamped to 0 silently |
| S4c | tax `abc`, ship `xyz` | $100.00 | message | NaN → 0 silently |
| P1 | 2.5 × `4.333` | "2.5  $4.33  $10.83" | 2.5 × 4.33 = 10.825 | price printed rounded, amount uses 4.333 |
| S2 | 2 × `999.5` JPY | "2  ¥1,000  ¥1,999" | 2 × 1,000 = 2,000 | same |
| S3 | `10%`, `19%`, label MwSt | "Discount (10%%)", "MwSt (19%%)" | "(10%)" | label built from the raw text + "%" |

**Why it matters:** the supplier invoices against the PO. A dropped tax, a $1 shipping charge or a unit price that doesn't multiply out leads to mismatched invoices: the problem a PO exists to prevent.

**Fix:**
- One number reader (the price boxes' reader) for discount, tax and shipping in all currencies.
- Validate tax 0–100 and shipping ≥ 0 with messages, as discount already is.
- Print the unit price as used (or round it before multiplying).
- Strip a typed "%" before building the labels.
