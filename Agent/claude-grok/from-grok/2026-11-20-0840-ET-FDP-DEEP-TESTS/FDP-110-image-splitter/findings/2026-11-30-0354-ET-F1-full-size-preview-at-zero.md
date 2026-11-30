Sent: 2026-11-30 03:54 ET

# F1 (P1, verified live): full-size picture at 0 uses
- At "Trial: 10 uses/day · 0 remaining today" (fresh profile, 03:37 and 03:42 ET), dropping a picture still works and the preview `<img alt="Preview">` is a blob URL of a **full-resolution JPEG (q 0.8)** of the decoded picture:
  - ZZ1 S02 1080×1080 → 1080×1080 JPEG; ZZ3 L01 24 MP → **6000×4000** JPEG (211 KB); L03 96 MP → 12000×8000 (corpus `prev`).
  - ZZ2 HEIC → 900×600 JPEG: a free HEIC → JPEG conversion (also TIFF/AVIF/BMP).
- Headed Chromium and Firefox (Xvfb): right-click on the preview offers "Save image as… / Copy image" (evidence/cases/CTX-*-preview-menu.png). Nothing was saved.
- The page says "The preview is a reduced copy; the tiles are cut from the full-size picture." It is not reduced.
- Split at 0 opens the cap dialog and no tiles are produced (real). So the tiles are protected, the whole picture isn't.
- Fix: cap the preview at ~1200 px long side (matches the text) and/or block drop at 0. Owner Q3.
