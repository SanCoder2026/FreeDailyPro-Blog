Sent: 2026-11-30 19:08 ET

# F1 (P1, privacy, first): pictures keep their GPS location, camera, owner and description data

Generated 2026-11-30 19:07 ET. Live, guest, *sim* outputs (the Blob the page builds for Download) + a real download after the 7 PM ET reset (real-a P01 "picture-p01-upright-gps.pptx", Chromium: same bytes, GPS inside). No P0 was found in this app, so this privacy finding comes first.

## What happens
A "Picture and text" slide keeps the photo file as it is when it is already small enough and upright. The original EXIF/PNG metadata goes into ppt/media of the .pptx.

| case | picture | in the deck (exiftool on ppt/media) |
|---|---|---|
| P01 (Chromium, Firefox, WebKit) | J02 upright JPEG 95 KB | **GPS 48.8584, 2.2945**, Make SECRET-MAKE-125, Model, Artist SECRET-ARTIST-125, ImageDescription SECRET-EXIFDESC-125 (byte-identical copy) |
| C01 (all three engines) | same picture inside the control-character deck | same: GPS, Make, Artist, description |
| P04 | PNG with eXIf + text chunk | **GPS**, Make, Artist, description, **PNG Comment SECRET-PNGCOMMENT-125** |
| P05 | JPEG named Holiday_Paris_SECRET-NAME-132.jpg | GPS, Make, Artist, description (the file name is **not** used: PASS) |
| P10 | truncated JPEG (3 KB) | kept as-is with GPS (and it is a broken picture) |
| P02, P03, P11, P13, P15 | portrait (orientation 6), WebP, 12000 px, orientation 3, 5000 px | re-saved by the browser → **no** GPS/camera data (good, but by accident) |
| P06, P12, P14 | GIF, CMYK JPEG, CJK file name | kept as-is (no metadata in these test files) |

- The same picture used on two slides is stored twice (P01: two 95 KB copies). Minor (P3).
- The page says "What you type and the pictures you add are used inside your browser tab and are not uploaded". That is true. But the downloaded deck carries where and with what camera each photo was taken, and nothing on the page says so. When the deck goes to a client, so does the location.

## Shared engine
The picture code is browser-DaCT5VyW.js. It is **byte-identical** to the module tested in #125 Images to PowerPoint and #132 Photo Slideshow Maker (#132 F1, P1). One fix covers all three.

## Fix
Re-encode every picture through a canvas (or strip APP1/APP13/XMP/eXIf/tEXt/iTXt/zTXt chunks) before embedding, and do it always, not only when resizing or rotating. Store a picture once when it is used twice. Optionally add a line under Privacy: "Location and camera details are removed from pictures."

Rerun: P01, P04, P05, P10, C01 → no GPS/Make/Artist/Comment in ppt/media (`python3 scripts/ana134.py <tag>`). Q1 asks whether this should be P0 for a deck that is made to be sent out.
