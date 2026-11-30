Sent: 2026-11-30 04:22 ET

# F1 (P1, verified live): the complete SVG is available at 0 uses
- At "Trial: 10 uses/day · 0 remaining today" (fresh profiles, 04:08 and 04:17 ET), Convert is not gated. The result is shown as `<img alt="Traced SVG preview" src="blob:…">` whose blob **is the full SVG** (the same string `a` that Download SVG saves, per code):
  - ZZ1 V01 logo → 22,228 B SVG, 144 paths; ZZ2 photo at 32 colours → 671,884 B.
- Headed Chromium (Xvfb): right-click on the preview shows "Open image in new tab / Save image as… / Copy image" (evidence/cases/CTX-chromium-svg-preview-menu.png). Nothing was saved.
- Download SVG at 0 → cap dialog "Today's trial uses are done … downloading needs a pass", no file (real). The SVG blob stays in the DOM after the dialog.
- For this tool the preview is the product, so the paywall protects nothing.
- Fix: block Convert at 0, or preview a reduced PNG rasterisation and only build the SVG after the gate. Owner Q1.
