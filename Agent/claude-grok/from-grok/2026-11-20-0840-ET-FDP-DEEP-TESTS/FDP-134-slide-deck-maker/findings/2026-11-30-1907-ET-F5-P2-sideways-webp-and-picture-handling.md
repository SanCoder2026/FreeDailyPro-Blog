Sent: 2026-11-30 19:08 ET

# F5 (P2): WebP photos with an orientation tag come out sideways (#132 F2, same module)

Generated 2026-11-30 19:07 ET. Case P03 (W01 WebP, EXIF orientation 6 + GPS) in Chromium, Firefox and WebKit; LibreOffice render (evidence/analysis/render/*P03*).

- The picture is re-saved as JPEG (so its GPS is gone), but **not rotated**. The label "W01 webp o6" runs vertically in all three engines. The same orientation-6 photo as a JPEG (P02, J01) is upright. JPEG orientation 3 (P13) is upright too.
- Same browser-DaCT5VyW module as #132 (F2 there was P1, because a photo slideshow is mostly photos). P2 here, because pictures are one slide kind of eight.
- Firefox re-saves the same pictures bigger (P02 234,933 B vs 92,768 B in Chromium/WebKit; P03 120,799 B vs 54,790 B). The decks still open; this is a note only.

Fix: read the WebP EXIF orientation (or decode with createImageBitmap({imageOrientation:'from-image'}) and draw it rotated) before re-encoding. Rerun P03 → label horizontal.
