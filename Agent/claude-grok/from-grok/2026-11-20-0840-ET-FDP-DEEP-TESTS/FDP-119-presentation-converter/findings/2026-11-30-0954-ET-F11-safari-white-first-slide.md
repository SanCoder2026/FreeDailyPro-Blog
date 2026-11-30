Sent: 2026-11-30 09:54 ET

# F11 (P1, live) Safari / iPhone: the first-slide preview of a photo deck stays white

Generated 2026-11-30 09:54 ET.

Recheck of the #114–#118 shared WebKit finding, on this tool's drop preview ("First slide of …", pptxRasterize, no upload for .pptx). Script px119-white.js, grab at 1.5 s and 8 s:

| deck | Chromium | Firefox | WebKit desktop | iPhone 13 (WebKit) | Pixel 7 |
|---|---|---|---|---|---|
| G07 12 photos | OK | OK | **white** (2.4 KB PNG) | **white** (in-page pixel std 0 at 1.5 s and 8 s) | OK (std 27) |
| G02 photo + charts, slide 1 | OK | OK | OK | OK (std 64) | OK |
| S03 text + table | OK | OK | OK | OK (std 36) | OK |

Evidence: analysis/white/*.png, analysis/white-G02-engines.png, analysis/engines-*.png (full-page, 5 engines).
Only the browser preview is affected; the server conversion of G07 is correct (12-page PDF). But a Safari user sees a blank "Before" and may think the file is broken. Same root cause as #114–#118 (shared renderer image-load race).
