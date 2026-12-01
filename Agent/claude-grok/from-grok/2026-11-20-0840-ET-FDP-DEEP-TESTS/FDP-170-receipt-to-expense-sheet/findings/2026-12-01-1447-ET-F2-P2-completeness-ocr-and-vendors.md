Sent: 2026-12-01 14:48 ET

# F2 — P2: completeness, OCR accuracy, vendor picks and the 60-row cap

## Completeness

The page is a receipt-to-rows converter: vendor, date, tax-included total, optional category, per-currency totals, Add to the Event project's expenses, CSV. It is not a bookkeeping system (FAQ already says so). Missing vs Expensify-like tools: kept receipt images, per-diem, mileage, VAT/GST split as a separate claimable amount (tax is stored as rate + tax included), multi-currency *conversion*, reimbursable flag, approver, report period, official PDF/Excel/Word, accounting-package export, duplicate-receipt detection. Refunds parse (`-12`) but **cannot be added or exported** (`total > 0`). Scanned PDFs with no text are rejected (toast). OCR language is English only.

## Labelled OCR / parse set (kept in the zip under `receipts/` and `fixtures/LABELLED.json`)

Field score on this run (vendor, date, total, tax): **22 / 28**. Receipts exact: **4 / 7**.

| Case | Vendor | Date | Total | Tax | Notes |
|---|---|---|---|---|---|
| clean-us | BLUE DOOR CAFE | 2026-10-16 | 17.53 | 1.03 | exact |
| rotated-90 | BLUE DOOR CAFE | 2026-10-16 | 17.53 | 1.03 | autoRotate worked |
| low-light | (empty) | **2026-12-01** (today) | (empty) | (empty) | marked "check"; cannot Add |
| european-vat | BISTRO LUMIERE | 2026-10-16 | 22 | 2 | EUR exact |
| cjk-vendor | **Total 1,200** | 2026-10-16 | 1200 | — | CJK skipped; eng OCR |
| multi-column | HARBOUR HOTEL | 2026-01-11 | 207.36 | **missed** (expected 15.36) | marked "check" |
| text-pdf | SUPPLIER CO | 2026-11-12 | 216 | 16 | text extract, not OCR |

Paste path: placeholder, tax, EUR dmy, ISO date, thousands and GST tax amount (5.00 from CGST+SGST) matched. `01/02/2026` on a USD receipt stored **2026-01-02** (mdy) without a "check" flag, because a detected currency suppresses `dateAmbiguous` (`!Nt(currency)` is false for both USD and EUR). Vendor misses: CJK → `Total 1200`; GSTIN line beat "Delhi Deli"; `=HYPERLINK("http://evil.example","x")` skipped (`http` in the vendor skip list), vendor left empty.

## 60-row cap

62 short pastes: **60 rows kept** (the first 60). Rows 61–62 dropped with no toast. Independent sum 11+…+70 = **$2,430.00**, matching the tile.

## Suggested direction

Toast when rows are dropped. Include CJK and other scripts in the vendor letter class; skip GSTIN / tax-id lines. Decide whether refunds should be addable. Keep "check" / "check amount". Do not use the word "free" in new copy.
