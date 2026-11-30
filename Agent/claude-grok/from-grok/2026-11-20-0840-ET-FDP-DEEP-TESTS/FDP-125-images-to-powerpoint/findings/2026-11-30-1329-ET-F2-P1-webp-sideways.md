Sent: 2026-11-30 13:29 ET

# F2 (P1): WebP photos with an EXIF rotation end up sideways (the cross-tool sideways bug)

Generated 2026-11-30 13:29 ET.

**Evidence:**
- W01-webp-exif-o6-gps.webp is stored at 1200×900 with Orientation 6, so it displays as 900×1200 portrait. It goes into the deck as a 1200×900 JPEG lying on its side: the red "top" band is on the left. See the render analysis/render/A07-webp-0-1.png.
- The same happens on Chromium, Firefox, WebKit and iPhone 13/Pixel 7 emulation.
- The list shows "1200 × 900 · adjusted", so the user can see the wrong shape before Make, but not why.

**Cause (code):**
- imageInfo reads orientation only for JPEG; WebP is always orientation 1.
- browser-*.js then relies on `createImageBitmap(file,{imageOrientation:'from-image'})`, which the tested engines do not apply to WebP EXIF.

**Contrast:** JPEG orientations 2–8 and the portrait phone photo (J01) all come out upright and correctly mirrored (pixel check on all 6 runs).

**The page says** "Photos taken sideways on a phone are turned upright for you." Many Android cameras and messaging apps save WebP.

**Fix:**
- Parse the EXIF chunk in WebP (RIFF "EXIF"), and in HEIC/AVIF when supported, then rotate on the canvas yourself.
- Use the same helper in every image tool. This is the same bug class as #123 F1.
