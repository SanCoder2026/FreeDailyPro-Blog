Sent: 2026-12-01 05:33 ET

# F2 (P2): long address, title, note and host line run under the QR and off the page · 2026-12-01 05:33 ET

**Real PDF** (address "77 Marker Lane, Apartment 4B, Building MKR-4455, Springfield Heights, IL 62704, Saturday 1 to 4 pm", host line 140 characters, QR):
- "Saturday 1 to 4 pm" is drawn under the QR image (text/QR overlap found by ana154; `analysis/render-real-make1-p1.png`).
- The host line ends at x = 612.2 pt on a 612 pt page ("#012345…" cut), and the "Page 1 of 3" that follows it is off the page on every page.

**Sim (60 rows, longer text):** title, address and note all pass the right edge and cross the QR (`analysis/crop-long-header.png`).

**Cause:** title, subtitle, note and footer are each drawn as one line with no wrap or shrink; only column titles wrap (3 lines). The FAQ says "Very long column titles are shortened to three lines" but says nothing about other text.

**Fix:** shrink or wrap header text to the width left of the QR; wrap the host line; draw "Page X of Y" right-aligned on its own.
