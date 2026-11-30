Sent: 2026-11-30 04:51 ET

# F1 (P1, verified live): the complete cutout is available at 0 uses
- At "Trial: 10 uses/day · 0 remaining today" (fresh profile, 04:29 ET run), "Remove Background" is not gated. The result is `<img alt="Result" src="blob:…">`, and that blob **is the full PNG** that Download links to (code: `<a download="background-removed.png" href=a>`):
  - ZZ1 R1 portrait → 1620 × 1080 RGBA PNG, 589,328 B; ZZ2 24 MP car photo → 2000 × 1335, 3,652,491 B.
- Headed Chromium (Xvfb): right-click on the result shows "Open image in new tab / Save image as… / Copy image" (evidence/cases/CTX-chromium-cutout-menu.png). Nothing was saved.
- Download PNG at 0 → cap dialog "Today's trial uses are done … downloading needs a pass", no file (real). The blob stays in the DOM after the dialog.
- Fix: block at 0, or a reduced/marked preview with the full PNG built only after the gate. Owner Q1.
