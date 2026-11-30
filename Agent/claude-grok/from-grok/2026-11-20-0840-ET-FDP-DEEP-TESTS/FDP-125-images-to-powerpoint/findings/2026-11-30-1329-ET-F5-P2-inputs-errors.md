Sent: 2026-11-30 13:29 ET

# F5 (P2/P3): inputs, limits and errors

Generated 2026-11-30 13:29 ET.

| input | result | note |
|---|---|---|
| JPG (baseline, progressive, grey, CMYK), PNG, GIF (animated, 3 frames kept), WebP (lossy, lossless, alpha → PNG), BMP 24/32 | added | the alpha WebP stays PNG RGBA |
| HEIC (portrait + GPS, landscape) | "Not added: … (HEIC; save it as JPG first)" on Chromium, Firefox and WebKit (Linux) | clear; real Safari/iOS decodes HEIC (rerun row; the HEIC full-range issue can only be checked there) |
| TIFF, SVG | "Not added: T01-tiff.tif", "S01-vector.svg", with **no reason** | P3: say "TIFF/SVG are not supported; convert to PNG" |
| text renamed .jpg, empty .png, PDF renamed .png | listed under "Not added", no reason | P3 |
| .txt dropped together with pictures | silently ignored | P3 |
| **truncated JPEG (3 KB of 43 KB)** | **added as is**, 1200×900; the slide is half grey, with no warning | P2: try to decode before accepting |
| **JPEG with 51 MB appended after the picture (X02)** | **added; the deck is 51.13 MB**; the extra bytes and the EXIF are inside | P2: the drop zone's maxSize 50 wasn't enforced for this 51.09 MB file; motion photos (Pixel/Samsung append a video) would also carry their hidden video into the deck |
| 12000×9000 JPEG | reduced to 2560 px in about 2.5 s | good |
| the same file twice | 2 slides | fine |
| 120 files | F3 | |

Reading and Make took about 2–2.6 s per case on every engine, and 5.8 s for the 51 MB file.
