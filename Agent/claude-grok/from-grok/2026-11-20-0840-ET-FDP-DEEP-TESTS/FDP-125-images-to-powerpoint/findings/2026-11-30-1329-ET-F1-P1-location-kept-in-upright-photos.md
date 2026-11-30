Sent: 2026-11-30 13:29 ET

# F1 (P1): location and camera data stay inside the deck for upright photos (undisclosed)

Generated 2026-11-30 13:29 ET. Every SECRET-*-125 value and the GPS point (48.8584 N, 2.2945 E) are fake. Outputs are *sim* (captured Blob).

**Evidence:** exiftool on ppt/media in the captured decks, the same on Chromium, Firefox, WebKit and iPhone 13/Pixel 7 emulation.

| input | in the .pptx | GPS | camera / artist / description |
|---|---|---|---|
| J02 upright JPEG (orientation 1, ≤ 2560 px) | **byte-identical original** | **kept** | kept (SECRET-MAKE/ARTIST/EXIFDESC-125) |
| J05 progressive JPEG | identical | **kept** | kept |
| X02 JPEG with 51 MB of data appended after the picture | identical, 51 MB | **kept** | kept, and the appended bytes too (F5) |
| P01 PNG with eXIf and text chunks | identical | **kept** | kept, plus PNG Author/Comment (SECRET-PNGTEXT/PNGCOMMENT-125) |
| G01 GIF | identical | — | GIF comment (SECRET-GIFCOMMENT-125) kept |
| J01 portrait phone photo (orientation 6), J03 orientations 2–8, J04 5000 px, X01 12000 px, WebP, BMP | re-encoded by the browser | removed | removed |

**Why P1 and not P0:**
- The page never claims to remove photo details. It says "JPG, PNG and GIF go in as they are" and "go into the presentation untouched".
- Its privacy claims are about uploads, and those hold: no POST over 445 bytes, telemetry only, no file names.
- But nothing tells the user that a deck made from holiday or site photos carries where each photo was taken. Anyone who receives the .pptx can extract it, for example by renaming it to .zip.
- Whether location is removed depends on whether the photo was upright or large. Users can't predict that.
- Q1 asks Santosh to decide.

**Fix (either):**
- Strip APP1 Exif/XMP and PNG text/eXIf chunks while keeping the pixels byte-exact (lossless segment removal, no re-encode), and say "location and camera details are removed".
- Or offer a "Keep photo details" switch, off by default.
- Link EXIF Remover for anyone who wants to check.
