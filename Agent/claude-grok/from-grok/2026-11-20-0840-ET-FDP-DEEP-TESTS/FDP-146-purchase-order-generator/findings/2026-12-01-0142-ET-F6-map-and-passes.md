Sent: 2026-12-01 01:43 ET

# F6 · Map and passes — 2026-12-01 01:42 ET

**Map:**
- PurchaseOrderGenerator config (title PURCHASE ORDER, meta Delivery date / Payment terms / Reference, signature "Authorised by") → TradeDocumentTool.
- Checks `ot` (tradeDoc `w`; discount validator).
- Totals tradeDoc `L`: line = round2(qty × price); discount % of subtotal; tax on taxable; shipping; 0-decimal path for JPY.
- PDF `ut()`: pdf-lib, A4/Letter, logo from the profile, a "(continued)" header and column heads per page, totals kept together, Page X of Y.
- Download `Me()`, gated, adds the trial line.

**Passes:**
- 17 cases: page = PDF = independent (outside F2).
- 50/200 lines page correctly.
- Validation messages are exact (discount, negative price, quantity, text price, names, description). The delivery-before-date warning works.
- RTL/CJK render; formula-like text is literal.
- A4/Letter; signature toggle; the profile logo prints.
- No leaks; no ad text in files; the video title matches.
