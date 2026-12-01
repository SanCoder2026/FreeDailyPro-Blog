Sent: 2026-12-01 02:41 ET

# F1 · P1 · Long receipts lose items and the TOTAL — 2026-12-01 02:40 ET

**Code:** `d.addPage([300, 500])`, start y = 470, each item uses 28 pt (`a -= 12` then `a -= 16`). There is no page-break check for items or totals; only the "Received by" block moves to a new page when y < 60.

| case | items | page Total (dom) | PDF |
|---|---|---|---|
| S12 | 20 | $5,079.49 | items 1–13 only; **no Subtotal/Tax/TOTAL**; "Received by" alone on page 2 |
| S13 | 50 | $14,281.14 | items 1–13 only; **no TOTAL**; 1 page |

- The rows from 14 on and the totals are drawn below the page (y < 0) and don't appear.
- The page discloses this only under Limitations ("a long list of items can run off the bottom"). Generate is not blocked and nothing warns at the button.

**Why it matters:** the customer gets a "receipt" without its total or with missing items. That is a wrong financial document, and it is charged as a Premium use.

**Fix:** continue items on extra pages with a "continued" header and keep Subtotal/Tax/TOTAL together on the last page (as TradeDocumentTool does). Until then, block Generate above about 12 items with a clear message.

Evidence: analysis/render/S12-*, S13-1, ana148.json.
