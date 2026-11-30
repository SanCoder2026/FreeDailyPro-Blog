Sent: 2026-11-30 03:33 ET

# F5 (P2): blur darkens transparent edges
- **Cause:** `lt()` in operations-CI86SogY.js box-blurs the raw RGBA from getImageData. Fully transparent pixels are (0,0,0,0), so black bleeds into the colour of edge pixels.
- **Test:** F03-alpha-disc.png (opaque red disc on transparent), Blur 100%.
  - 22,508 partly transparent edge pixels: mean R = 124 (Chromium, WebKit) and 143 (Firefox); min 0 / 17.
  - A correct premultiplied blur gives R = 255 everywhere.
  - Over white, it shows as a grey/black ring: analysis/A01-blur-halo-site-vs-premultiplied.png (left = site, right = premultiplied).
- **Fix:** premultiply before blurring, then un-premultiply.
