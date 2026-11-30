Sent: 2026-11-30 16:24 ET

# F9 (PASS): placement, coverage, engines and .pptx privacy

Generated 2026-11-30 16:23 ET. *sim* outputs, checked by scripts/ana130.py and LibreOffice renders.

- **Placement:** centre and six edge/corner positions, on top (end of spTree) and behind (start of spTree), opacity 5–100 (`<a:alpha>`), angle −90..90 (rot), font list, colour, bold, fixed size: all written exactly as chosen (A01–A04, A17, B01, B02).
- **Coverage:** every slide, including the **hidden slide (still hidden afterwards)** and the title-only slide; slide lists (1,3-5) exact (A06).
- **Aspect ratios:** 16:9, 4:3 and portrait centred correctly; a portrait picture mark fits (C01–C03).
- **Special characters:** & < " escaped (A12). Arabic and emoji render in LibreOffice.
- **Decorative flag** set (screen readers skip the mark).
- **Opens:** 24/24 outputs open in LibreOffice; 22/24 in python-pptx (A13/X01 fail, F1). Renders before/after: analysis/main-before-after.png.
- **Engines:** A01, A09, B01, D01 byte-identical on Chromium, Firefox, WebKit, iPhone 13 and Pixel 7 (analysis/engines-identical.txt).
- **Privacy:** no POST with file data for any .pptx case (only insight/funnel hits); the picture is not uploaded; no storage of the deck (storage keys: usage/device/recent tools only; IndexedDB empty); reload returns to the drop zone.
- **No FreeDailyPro string** in any output (no mark added to the deck).
- **Honest text:** "does not protect it", "not to the master", "full-page picture or solid shape can hide it".
