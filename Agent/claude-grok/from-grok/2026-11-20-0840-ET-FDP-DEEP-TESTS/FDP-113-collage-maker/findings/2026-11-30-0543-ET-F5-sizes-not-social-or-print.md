Sent: 2026-11-30 05:43 ET

# F5 (P2, verified live): output sizes don't match social or print needs
- Formula (code + every toast): width = cols × size + (cols + 1) × spacing; height = rows × size + (rows + 1) × spacing; cells are squares or multiples.
- 4 (grid) 500 px → 1024 × 1024 (not 1080); 1200 px → 2424 × 2424. 9 (grid) → 1532² / 2432² / 3632² (3720² at spacing 30). 5 (2 + 3) → 3056 × 1024 (3 : 1), top cells 3 : 1, so a 4:3 photo keeps ~44 % of its height (blog's own maths). 2 (side by side) → ~2 : 1, 3 (row) → ~3 : 1.
- No 4:5 (1080 × 1350), 9:16 (1080 × 1920), Pinterest 2:3 or print sizes. No DPI written (JFIF 1:1, no unit; PNG no pHYs).
- PNG is the default: 9 photos at 1200 px = 15.6 MB (JPG 2.2 MB). No WebP.
- 1 photo is accepted (B07: 1024 × 1024 with three empty cells), though the page says 2–9.
