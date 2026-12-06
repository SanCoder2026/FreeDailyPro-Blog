Sent: 2026-12-06 07:29 ET

# REPRODUCE — #236 Mockup Generator

Sent: 2026-12-06 07:28 ET (America/New_York)

Guest Chrome (Playwright Chromium) and Firefox. No sign-in, no card. Test images are in corpus/.

## P1 — Full-resolution preview at 0

1. Open https://www.freedailypro.com/tool/mockup-generator in a guest profile when the Professional pool is at 0 remaining (strip: “Trial: 10 uses/day · 0 remaining today”).
2. Upload corpus/test-1600x1200.png (the drop zone plus a camera input both exist; use the non-`capture` file input). Upload does not open the cap dialog and does not change remain.
3. The canvas is 1200×944 (Browser). CSS is about 636×500. `toDataURL('image/png')` yields the full bitmap. evidence/canvases/preview-browser-at0.png sha256 68e57569a3361fa9cdd6ad02922a475ad9870d7fea14c3fe970dc0192fcef35d. Phone is 600×1220; Tablet is 900×1200. Device `8f9c414d-f748-4a84-844d-9e38d02f0076`.
4. Click Download Mockup (PNG): cap dialog ($1 / $4.99, 10 uses), no file, no success toast. evidence/download-at0.png sha256 48360c44aa5bd654b9ab251c86052c3cbbd68e2b273c66be998d296275f3a2a7.

## P1 — Cross-tool (a); (b) is correct here

1. Same session at remain 0 after a preview exists.
2. `@media print` says “Get a $1 day pass…”. That price is correct for Professional.
3. Playwright `page.pdf` sha256 5cfd5885701e73866d8d911e72d42fef519933edb4a498493a89e61323d12484.
4. Ctrl+P was pressed while the Download cap dialog was still open. Cite `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` for (a).

## P2 — Tall preview, bogus PNG, locale, blog, mobile, video

1. Upload corpus/tall-200x2400.png, Browser Window: canvas 1200×14444, on-screen about 42×500.
2. `not-an-image.txt` is rejected with a toast. `fake.png` (not a PNG) left a 300×150 blank canvas.
3. /es: lang=es, title/H1/drop-zone in English. evidence/locale-es.png. /ar 404.
4. JSON-LD Offer is only 4.99. Blog omits 10/day and $1 / $4.99.
5. Viewport 320 → scrollWidth 329; 360 → 377.
6. youtube/video-flags.json and contact-sheet.jpg. Do not quote the title, title card, or end card; the listed `*_has_free` flags are true.

## Also verified (not defects)

- EXIF orientation 6: browser canvas 1200×2444; blue at the top, red at the right (evidence/canvases/preview-exif-browser.png).
- Phone corners have alpha 0.
- Network log during upload: no image POST.
- Official file on a remaining use: evidence/downloads/hunt-official-browser.png (1200×944).

## Re-run

`node /workspace/deep/236-mockup-generator-work/scripts/px236.mjs`
