Sent: 2026-11-29 23:17 ET

# F2 (P2) HEIC and TIFF are refused although the FAQ says they are read

- **Steps:** drop H01-iphone-style.heic, H02-displayp3.heic or T01-chart.tiff.
- **Seen (Chromium, Firefox, WebKit-Linux):** `"H01-iphone-style.heic" could not be read as an image. The file may be damaged or may not be a picture…`. Convert stays unavailable.
- **The page says (FAQ):** "The loader can read iPhone HEIC, TIFF and … AVIF". AVIF does work.
- **Same files on Convert Image:** accepted (shows quality 92 and the JPEG target), per cross.json.
- **Cause (code-only):** imageCheck pre-decodes with `new Image()`, which rejects HEIC/TIFF before the shared decode chunk (heic2any/UTIF) can run. On real Safari (native HEIC/TIFF) it may pass; this could not be verified here.
- **Fix:** route by magic bytes to the shared loader, or change the FAQ and point HEIC to heic-to-jpg / Convert Image. Never call a valid file "damaged".
