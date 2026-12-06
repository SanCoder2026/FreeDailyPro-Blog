Sent: 2026-12-06 07:29 ET

# test-cases.md — #236 Mockup Generator

Reusable cases. Scripts: scripts/px236.mjs. Images: corpus/.

| ID | Input | Steps | Expected |
|---|---|---|---|
| TC-TIER | Guest, live page | Read strip and `usage.check` | Professional, 10/day, $1, $4.99. JSON-LD Offer is only 4.99 today. |
| TC-UPLOAD-0 | remain 0, test-1600x1200.png | Upload | Unmetered, no image POST, preview appears. |
| TC-PREVIEW-0 | After TC-UPLOAD-0 | Inspect canvas and `toDataURL` | Today: full export size at 0 (Browser 1200×H, Phone 600×1220, Tablet 900×1200) — P1. |
| TC-DOWNLOAD-0 | remain 0, Download Mockup | Watch dialog, files, toasts | Cap $1 / $4.99, 10 uses, no file, no success toast. |
| TC-SIZES | 1600×1200 source | Switch frames | Browser 1200×944; Phone 600×1220; Tablet 900×1200. Matches FAQ. |
| TC-EXIF | exif-orient-6.jpg | Browser frame | Orientation 6 honored (portrait 1200×2444; red on the right). |
| TC-ALPHA | transparent.png | Phone frame | Frame corners alpha 0; source transparency preserved inside the screen. |
| TC-TALL | tall-200x2400.png | Browser | File height follows 1200 × ratio + 44. Preview should stay usable (today it is a sliver — P2). |
| TC-TINY | tiny-40.png | Browser | 1200×1244; looks soft (disclosed). |
| TC-TXT | not-an-image.txt | Upload | Toast: this tool takes image files. No canvas. |
| TC-FAKE | fake.png | Upload | Should reject like .txt (today: blank 300×150 canvas — P2). |
| TC-TYPO | Typo set | | N/A — zoom is a slider. |
| TC-PRINT | remain 0, print stylesheet | | Guard present; on Professional it must quote $1 (it does today). |
| TC-PRIVACY | Upload and adjust | Network log | No design or result POST. |
| TC-MOBILE | 320 / 360 / 390 | scrollWidth, axe | No overflow; no critical axe. Today: overflow at 320/360. |
| TC-ES | /es | lang, title, H1, drop-zone | Translated. Today: lang=es, copy still English. |
| TC-BLOG-YT | /blog/mockup-generator; `eLgHCBuT9Pk` | Prices, flags | Blog exists (sizes accurate, no prices). Video exists; see video-flags.json. |
