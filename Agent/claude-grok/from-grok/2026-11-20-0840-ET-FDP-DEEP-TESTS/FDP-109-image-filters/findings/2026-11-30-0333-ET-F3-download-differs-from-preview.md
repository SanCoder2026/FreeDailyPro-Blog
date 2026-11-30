Sent: 2026-11-30 03:33 ET

# F3 (P2): the download is not what the preview shows
- **(a) Badge.**
  - `Tt` → `it` → `oa` in ToolPage-BgjjczZR.js stamps two "Created with FreeDailyPro.com" pills on PNG/JPEG/WebP for non-Pro users, unless the tool slug matches `/qr|barcode|favicon|icon|exif|compress|convert|heic|svg|ocr|scan|sprite|resize|crop|rotate|flip/`. image-filters doesn't match.
  - Size: height 5.5% of the short side (min 22 px); width about 25% of a 1000-px image; at the top-right and bottom-right.
  - Skipped when the image is over 40 MP or under 160×100.
  - The preview canvas never shows it. Only the small line under Download says so. FAQ "Is the download the same size as the preview…", How to use, and blog "what you see matches the file you get" don't mention it.
  - Example: evidence/results/sim/M02-sepia-100--filtered_F01-chart.png vs simraw.
- **(b) Blur at low strength.**
  - radius = round(strength/100 × 6 × width/1000). At the minimum 5% this is 0 for widths under ~1667 px (F01 1000 px and F05 300 px: output byte-identical to the input).
  - On F02 (4000 px) at 5%: the file has a 4-px edge (radius 1), but the preview at 1200 px has radius 0.36 → 0, so it shows **no blur**. Image: analysis/B01-blur5-preview-sharp-vs-download-blurred.png.
- **(c) Tall images.** F07 200×3000 at 100%: the preview is 80×1200 (radius 0.48 → 0, sharp) and the file has radius 1.2 → 1 (blurred).
