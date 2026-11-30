Sent: 2026-11-30 15:19 ET

# F6 (PASS): core resizing, file integrity and upload privacy for .pptx

Generated 2026-11-30 15:18 ET.

- **Opens:** all 29 captured outputs (23 main + 6 extra, including the converted .ppt and .odp) open in python-pptx. The 9 rendered in LibreOffice convert cleanly (the SmartArt exception is in F3).
- **Geometry**
  - Pictures, shapes, connectors, text boxes, tables (gridCol and row heights scaled with the frame), chart frames (chart XML text scaled) and groups (the group xfrm scaled; children follow through chOff/chExt) all scale consistently.
  - In Fit and Fill, aspect ratios are kept for everything except full-slide pictures (F2).
  - Layouts and masters are scaled too.
- **Text:** "text at 75%" for 16:9 → 4:3. Sizes go 44→33, 24→18, 12→9 and 8→6 pt; line widths 3→2.25 pt; normAutofit kept.
- **Modes:**
  - Fill keeps 100% and reports the shapes that now cross the edge ("9 shapes now sit partly or wholly outside").
  - Stretch distorts as stated.
- **Hidden things stay hidden in the file:** hidden="1" shapes, cropped picture areas (srcRect) and hidden slides (show="0"). Notes are untouched and notesSz is kept.
- **Upload privacy (.pptx):**
  - No request carries any part of a .pptx. The only POSTs are insight.hit and funnel.hit (≤ 431 bytes) and, for Drive, the cap dialog.
  - The 87 MB, 60-slide deck is read in 6.8 s and resized without any upload (X04).
- **Compression:** outputs are deflated, about the same size as the input (935 KB → 935 KB; 86.86 MB → 86.86 MB).
- **Engines:** A01, B01, B05 and D01 give identical content on Chromium, Firefox, WebKit, iPhone 13 and Pixel 7 (analysis/engines-identical.txt).
