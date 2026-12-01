Sent: 2026-12-01 05:56 ET

# F2 (P2): "print-ready" PDF without trim box or crop marks; trial mark crosses the trim · 2026-12-01 05:55 ET

**Measured (real PDF and 9 sim PDFs):**
- Page 270.24 × 162.24 pt = 3.7533 × 2.2533 in (3.5 × 2 in + 0.1267 in bleed each side) ✔.
- One 1126 × 676 px RGB picture per page = 300 ppi ✔. No text layer for the card content.
- **TrimBox = BleedBox = MediaBox** (no trim information for the printer) and **no crop marks**.
- **Mark (real):** dark badge x 172.8–261.8 pt, y 141.8–153.8 pt from the top. Trim is x 9.12–261.12, y 9.12–153.12, so the badge runs 0.68 pt (0.24 mm) past the trim at the right and the bottom and sits fully outside the 0.125 in safe area. Trimming clips its edge; it covers the accent stripe (`analysis/real-outputs.png`: red = trim, yellow = safe line).
- PNG: 1050 × 600 RGBA with no dpi tag; marks at top right and bottom right, as the on-page note says.

**Page wording:** the title says "Design Print-Ready Business Cards" and the button "Print-ready PDF (front + back, bleed)". The FAQ is candid that the file is RGB and "not a press-prepared document".

**Text vs trim:** all text stays ≥ 3.73 mm inside the trim (9 cases), so this is not P1.

**Fix:** set TrimBox (and BleedBox) on each page, offer crop marks, put the trial mark inside the safe area; write a 300 dpi tag into the PNG.
