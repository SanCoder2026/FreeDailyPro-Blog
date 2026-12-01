Sent: 2026-12-01 02:21 ET

# F2 · P2 · Totals problems shared with #146 (same engine) — 2026-12-01 02:20 ET

TradeDocumentTool-4a4llOYU.js is byte-identical on both pages, and every #146 F2 case reproduces:

| case | typed | tool | correct |
|---|---|---|---|
| S2 | JPY `10%`, `8%`, `1,000`; 3 × 1234 + 2 × 999.5 | ¥6,701, no discount/tax lines | ¥6,541 |
| S17 | `1,5` × `1.234,56`, ship `1.000,50` | $1,852.84 (ship $1.00) | $2,852.34 |
| S4a | tax `500` | $600.00 | blocked |
| S4b | tax `-5`, ship `-20` | $100.00, lines hidden | message |
| S4c | `abc`, `xyz` | $100.00 | message |
| Q1 (real) | 2.5 × `4.333` | "2.5 $4.33 $10.83" | price as used |
| S2 | 2 × `999.5` JPY | "2 ¥1,000 ¥1,999" | same |
| S3 | `10%`, `19%` | "Discount (10%%)", "MwSt (19%%)" | "(10%)" |

**Fix once in tradeDoc/TradeDocumentTool;** it covers Quote, PO and Packing Slip.
