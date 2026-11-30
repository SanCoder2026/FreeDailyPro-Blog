Sent: 2026-11-30 10:14 ET

# F6 (P2, live) Safari: blank slide thumbnails; hidden objects drawn in previews

Generated 2026-11-30 10:14 ET.

- **WebKit desktop, G07-12photos:**
  - The "Slide 2" thumbnail next to the issues stays blank: pixel std 0 at 3 s and at 12 s (analysis/thumbs-white.json).
  - Chromium and Firefox thumbnails have content.
  - Thumbnails are lazy-loaded, so only the ones in view could be measured; iPhone 13 and Pixel 7 had none in view.
  - This is the same renderer race as #114–#119.
- **Previews draw hidden objects:** the Before and After previews on P01 show "SECRET-HIDDEN-SHAPE text" and the hidden picture (screenshot live/main/shots/P01-fix.png). This doesn't affect the written file.
- **Reports match across engines:** Firefox, WebKit, iPhone 13 and Pixel 7 gave the same report as Chromium (GT01: 6/11/1; G07: 12/12/1), and the same corrected file (750,359 bytes).
