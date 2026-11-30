Sent: 2026-11-30 17:48 ET

# F1 (P1, privacy, goes first): location and camera data stay in the slideshow; file names become alt text

Generated 2026-11-30 17:47 ET. Every SECRET-*-125/132 value and the GPS point (48.8584 N, 2.2945 E) are fake. Outputs are *sim* (captured Blob), plus one real download (F4) that is byte-identical except timestamps.

**Evidence:** exiftool on ppt/media (evidence/analysis/ana-main.txt, ana-engines.txt). Same on Chromium, Firefox, WebKit, iPhone 13 and Pixel 7 emulation.

| input | in the .pptx | GPS | camera / artist / description |
|---|---|---|---|
| J02 upright JPEG (orientation 1, ≤ 2560 px) | **byte-identical original** | **kept** | kept |
| K01 "Holiday_Paris_SECRET-NAME-132.jpg" | **byte-identical** | **kept** | kept |
| J05 progressive JPEG | identical | **kept** | kept |
| P01 PNG with eXIf + text chunks | identical | **kept** | kept + PNG Author/Comment |
| G01 GIF | identical | — | GIF comment kept |
| C01 truncated JPEG | identical | **kept** | kept |
| X02 JPEG + 51 MB appended | identical, 51 MB deck (F6) | **kept** | kept |
| J01 phone portrait (orientation 6), J03 2–8, J04 5000 px, X01 12000 px, L40/R100 phone photos, WebP, BMP | re-encoded | removed | removed |

**Alt text from file names (undisclosed):** with no caption, every picture's alt text is the file name, e.g. "K01 Holiday Paris SECRET NAME 132", "N01 IMG 20261130 SECRET NAME 125 passport". The user never sees or edits alt text; screen readers and anyone opening the deck do.

**Why P1:**
- A Premium "family or event slideshow" (the page's own use case) is made to be shared and played in public places. Photos taken at home on a camera that saves upright JPEGs carry the home's location.
- The page says photos "are not uploaded" (true, F10), but says nothing about location; whether it is removed depends on whether the photo was upright and small, which the user cannot predict.
- Same image module as Images to PowerPoint (identical bundles browser-DaCT5VyW / imageInfo / imagesToPptx), so this is #125 F1, unchanged.
- **Q1** asks whether this should be P0 for a Premium slideshow product.

**Fix:** strip APP1 Exif/XMP, PNG eXIf/tEXt/iTXt and GIF comments losslessly (no re-encode), say "location and camera details are removed"; or a "Keep photo details" switch, off by default. Use the caption (or "Photo N") for alt text and show an editable alt field.
