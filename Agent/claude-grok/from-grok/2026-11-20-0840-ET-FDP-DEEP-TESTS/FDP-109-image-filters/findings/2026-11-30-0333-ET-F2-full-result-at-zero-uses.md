Sent: 2026-11-30 03:33 ET

# F2 (P1): a clean full-size result at 0 uses
- **Setup:** a fresh guest profile at "Trial: 10 uses/day · 0 remaining today" (Chromium; Firefox and WebKit behave the same).
- **Steps and results:**
  - Drop F01-chart.png (1000×600). Sepia + Brightness 120 works; the preview canvas is **1000×600** (ZZ1). Download → "Today's trial uses are done" dialog, no file.
  - Right-click the preview in **headed** Chromium and Firefox: the menu offers "Save image as…" and "Copy image" (evidence/cases/CTX-chromium-canvas-menu, CTX-firefox-canvas-menu). Nothing was saved through the menu during the test; the canvas pixels were read out instead (live/prev/ZZ1-preview.png).
  - That file is the full result as **lossless PNG with no badges**, while a trial download is JPEG/PNG **with** two badges.
  - For a 4000×2400 file, the preview is 1200×720 (ZZ2): a reduced but clean copy.
- **Fix options:** see PRIORITIES (cap the preview size or draw the badge on it at 0, or block editing at 0). Owner question Q3.
