Sent: 2026-12-01 03:00 ET

# F7 · Which #146/#147/#148 findings reproduce here

The Desk is **not** on the TradeDocumentTool or ReceiptMaker engines. It shares the desk framework (`auditLog`: project file, packet ZIP, log) with the other Desks, plus `money`, `csv`, `simplePdf` and the Business Profile.

| finding | here | how |
|---|---|---|
| Yen "%" bugs | **N/A**: no percent, tax or discount fields. Yen prints ¥ with no decimals in the PDF; the CSV has ".00" (F6) | code, sim |
| European-format numbers | **REPRODUCED**: "1.234,56" → 1.23, "1,5" → 15, "€50" → 0 | sim-module (money) |
| unvalidated tax | **N/A** (no tax) | code |
| negatives | **NOT REPRODUCED**: amounts clamped to ≥ 0; an overpayment is accepted silently (F3) | code |
| rounding | **NOT REPRODUCED**: integer cents; statement totals match Decimal | sim + ana149 |
| "%%"/NaN label | **N/A** | code |
| form lost on reload | **BY DESIGN**: state only, with a beforeunload warning when dirty; the page says to save the file. Live: unverified, gated | code |
| profile behaviour | clients import from and export to the Business Profile (localStorage); an invoice entry bumps the Profile counter. Whether Save profile still costs a Premium use inside the Desk: unverified, gated | code |
| ledger duplicates | intended "Duplicate" button; the #148 ProjectBar ledger is not used here | code |
| pass-key warning | **NOT REPRODUCED**: the desk project file holds app, desk, version, saved and data, with no passKey | code |
| unlabelled fields | Desk inputs have labels or aria-labels in code; live unverified. The paywall page has 1 label-content-name-mismatch | code, axe |
| long names past the margin | **REPRODUCED**: the statement subtitle runs off the page and invoice numbers are clipped (F2) | sim |
| long-receipt cut-off | **NOT REPRODUCED**: 120 rows → 3 pages, headers repeated | sim |
| cap dialog mark sentence | **N/A**: no cap dialog | live |
| mobile overflow / /ar 404 | **REPRODUCED** | live |
