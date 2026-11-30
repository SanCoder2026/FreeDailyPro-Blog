Sent: 2026-11-30 13:29 ET

# F6 (PASS): JPEG orientation, order, layout and opening

Generated 2026-11-30 13:29 ET.

- **Orientation:** J01 (a portrait phone photo, Orientation 6) and J03 orientations 2, 3, 4, 5, 7 and 8 are all upright and un-mirrored in the deck, checked by pixels (red top band, green left strip) on Chromium, Firefox, WebKit and both phone emulations. The list marks them "· adjusted". The only exception is WebP (F2).
- **Order:**
  - Files are sorted by name with numbers read as numbers (photo2 before photo10), as the FAQ says.
  - Up/down arrows, remove and drag-and-drop all work (A17: [2,3,4,5] → move 2 down → remove 4 → drag the 3rd to the top → add 2 more → [5,3,2,G01,J02]). The deck follows the list exactly.
  - Changing anything clears the made deck, so Make must be pressed again (code: `useEffect(() => f(null), [list, ratio, fit, captions, background])`; *code*, not a live step).
- **Slide size:** 16:9 is 12192000×6858000 and 4:3 is 9144000×6858000.
- **Captions:** come from file names ("N01 IMG 20261130 SECRET NAME 125 passport", "N02 東京 夜景 🚀"). Emoji render in LibreOffice; the CJK characters in the caption were not legible in the 50 dpi render, so that is unverified.
- **Alt text:** every picture gets the cleaned file name, captions on or off, as the FAQ says.
- **Metadata:** dc:title is the cleaned file name for a 1-picture deck and "Pictures" otherwise. Creator and company are empty. Download name is pictures.pptx.
- **Opening:** every captured deck (41) opens in python-pptx, and LibreOffice renders A05, A07, A08, A12, A13 and A14 with the right page counts.
- **Privacy:** nothing is uploaded. POSTs are insight/funnel telemetry (≤ 445 bytes, no names), plus an ad tracker (admaster.cc) sending 0 bytes.
