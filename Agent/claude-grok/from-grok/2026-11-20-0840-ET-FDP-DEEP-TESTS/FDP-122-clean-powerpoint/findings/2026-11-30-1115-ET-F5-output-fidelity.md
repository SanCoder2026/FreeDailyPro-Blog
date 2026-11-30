Sent: 2026-11-30 11:15 ET

# F5 (PASS): the cleaned file opens and the layout is intact

Generated 2026-11-30 11:15 ET · *sim* outputs · evidence: analysis/render.json, render/*, scan-main.json (pythonPptx, badXml).

- **Opens:** python-pptx opens all 16 cleaned outputs, and every XML part parses.
- **Layout:** in LibreOffice renders (K01, S01, P01, G07, R01, X01, G04, S08) every visible slide is pixel-identical to the source; the mean difference is 0 on all 39 pages.
- **Slide counts:** they fall exactly by the number of hidden slides.
- **Size:** the file shrinks when a hidden slide's own pictures go (K01 330 KB → 55 KB).
- **Engines:** Chromium, Firefox, WebKit, iPhone 13 and Pixel 7 produce identical bytes (K01-all7: 55,582 bytes each) and identical reports.
- **Uploads:** a .pptx is never uploaded; telemetry carries no file data.
- **Not yet checked:** desktop PowerPoint (rerun row).
