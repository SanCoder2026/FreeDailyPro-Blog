Sent: 2026-11-30 12:02 ET

# F1 (P1): portrait phone photos are never compressed

Generated 2026-11-30 12:02 ET · live on Chromium, Firefox, WebKit, iPhone 13 and Pixel 7 · evidence: results/main A1–A6, analysis/ana-main.json (slide4 image7.jpg), code now/js/pictureCodecBrowser.pretty.js lines 339–340.

## Intent
The page sells this tool for "a deck full of phone photos [that] is slow to open". Most portrait photos from phones are stored landscape with an EXIF Orientation flag (6 or 8), and PowerPoint keeps the original bytes when such a photo is inserted.

## What happens
- **Code:** any JPEG whose EXIF orientation is not 1 gets `leaveAlone = "stored sideways"` and is copied unchanged, at every level including Smallest (quality 30, 48 dpi).
- **Test:** M01 slide 4 holds a 4000×3000 photo (3.06 MB) flagged Orientation 6, shown 4 in wide (1000 dpi). It stays 3.06 MB at Default, Medium, Strong and all six target-size steps.
- **Same photo kept its data:** GPS 40°44'55.74"N 73°59'7.54"W and camera "SECRET-EXIF-MODEL-123" survive in every output (F4).
- **Disclosure:** the inventory says "2 pictures will be left alone: … stored sideways", and the result says "Left alone: … 1 stored sideways". Both are honest, but a user doesn't know what "stored sideways" means or that it covers every portrait phone photo.
- **Impact:** a deck of 30 portrait phone photos would get almost no smaller at any level.

## Outcome wanted
Decode with `imageOrientation: "from-image"` (or rotate in the canvas), save the pixels upright, and remove the Orientation tag. The picture frame needs no change, because PowerPoint already shows the photo rotated. Retest with T1.
