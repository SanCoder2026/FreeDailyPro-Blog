Sent: 2026-12-01 05:09 ET

# F4 (P3): barcodes scan, but are short and wider than the page says 2026-12-01 05:08 ET

Mode: sim-module (site's own labelPdf + JsBarcode in the test browser), decoded independently with **zxing-cpp and zbar** at 600 dpi (`scripts/ana153.py`, `evidence/analysis/ana153.json`).

- **20 of 20 barcodes decode** in both decoders with the right data:
  - EAN-13 with 12 digits → check digit 1 added (4006381333931);
  - EAN-8 with 7 digits → 96385074;
  - UPC-A with 11 → 036000291452;
  - ITF-14 with 13 → 15400141288763;
  - Code 39 "abc-123" → ABC-123 (uppercased);
  - Code 128 ✔.
- A wrong EAN check digit is refused with the right digit named ✔. Accented Code 128 is refused ✔. Too-narrow labels are refused ✔.
- **Size** (`analysis/barcode-size.md`, measured from the PDF): the tool uses the **widest** module it can (up to 1.6 pt = 0.56 mm, 154–171% of nominal) and caps bar height at 34 pt = **12 mm** (7.8 mm on 5160).
  - That keeps only **21–34% of the GS1 bar height** for that width.
  - The page says "Barcodes use the narrowest bar width that scanners read reliably", which is the opposite of the code.
  - Truncated EAN/UPC codes are a known problem for omnidirectional shop scanners.

Fix: use a module near 100% (0.33 mm) and give the height back to the bars; correct the Limitations sentence. The GS1 policy wording is Q3.
