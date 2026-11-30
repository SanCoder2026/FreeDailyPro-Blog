Sent: 2026-11-30 17:48 ET

# F5 (P2): over 200 photos, it drops the wrong one and says "the first 200"

Generated 2026-11-30 17:47 ET. Case C03: photo1.jpg … photo201.jpg selected at once (Chromium).

- Notice: "Only the first 200 pictures were added; a slideshow here can hold up to 200."
- Kept: photo1…photo98, photo100…**photo201**. Dropped: **photo99** (the 200th in the browser's alphabetical file order, where photo99 sorts last).
- **Cause (code):** `n.slice(0, s)` runs before the natural-name sort, so "first 200" means first in the file picker's order, not the slideshow's.
- Same as #125 F3 (100 cap). C02 (exactly 200) is fine: 200 slides, 1.88 MB, 5.6 s.
- **Fix:** sort first, then slice; name the photos left out.
