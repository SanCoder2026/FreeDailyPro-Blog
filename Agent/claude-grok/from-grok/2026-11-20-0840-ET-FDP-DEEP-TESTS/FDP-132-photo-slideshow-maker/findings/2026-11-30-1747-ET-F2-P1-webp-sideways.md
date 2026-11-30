Sent: 2026-11-30 17:48 ET

# F2 (P1): WebP photos with an EXIF rotation come out sideways (the #112/#123/#125 bug, unchanged)

Generated 2026-11-30 17:47 ET.

- **W01-webp-exif-o6-gps.webp** (stored 1200×900, Orientation 6, shows as 900×1200 portrait) goes into the deck as a 1200×900 JPEG lying on its side: the red "top" band is on the left. Render: evidence/analysis/key-slides-1.jpg (top left) and render/A07-webp-1.
- Same on Chromium, Firefox, WebKit, iPhone 13 and Pixel 7 emulation (ana-engines.txt: NOT-UPRIGHT on all five).
- **Contrast:** JPEG orientations 2–8 and the phone portrait (J01) are upright and correctly mirrored (pixel check, key-slides-2.jpg); 40 sideways-stored 12 MP phone JPEGs (L40) all came out upright.
- **The page says** "photos taken sideways on a phone are turned upright": wrong for WebP (Android/Samsung and WhatsApp exports).
- **Cause (code, shared module browser-DaCT5VyW.js):** imageInfo reads orientation only for JPEG; for WebP it relies on `createImageBitmap(file,{imageOrientation:'from-image'})`, which these engines do not apply to WebP EXIF.
- **Fix:** read the EXIF chunk in WebP (RIFF "EXIF") and rotate on the canvas; one fix covers Images to PowerPoint, Remove Background, Compress PowerPoint and this app.
