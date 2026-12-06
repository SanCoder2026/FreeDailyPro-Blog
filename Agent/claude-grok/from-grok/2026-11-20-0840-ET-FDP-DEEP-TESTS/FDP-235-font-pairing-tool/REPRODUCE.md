Sent: 2026-12-06 07:21 ET

# REPRODUCE — #235 Font Pairing Tool

Sent: 2026-12-06 07:19 ET (America/New_York)

Guest Chrome (Playwright Chromium) and Firefox. No sign-in, no card.

## P1 — Preview CSS at 0 (full CSS + font links)

1. Open https://www.freedailypro.com/tool/font-pairing-tool in a guest profile when the Professional pool is at 0 remaining (strip: “Trial: 10 uses/day · 0 remaining today”).
2. Eleven pairing cards are already visible.
3. Click Preview CSS on the second card (Playfair Display + Source Sans 3). A `<pre>` shows font-family lines and `@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Source+Sans+3:wght@400;500&display=swap')`. The text is selectable. Device `a741d06b-4019-4b82-85a5-09479578a181`. evidence/preview-css-playfair-at0.png sha256 722921a050a1dca5e31d933221d9576a4368357337c0dfcf61aea67085bcc793. analysis/preview-css-playfair.txt.
4. Click Copy CSS: cap dialog ($1 / $4.99, 10 Professional trial uses), no “Copied CSS + font import” toast. evidence/copy-at0.png sha256 f32f2b4992d9651161db77974ec6bbd35251d8eabe407fc98ad9746a541b54ea.

## P1 — Cross-tool (a); (b) is correct here

1. Same session at remain 0.
2. `@media print` says “Get a $1 day pass at freedailypro.com to print this.” That price is correct for Professional.
3. Playwright `page.pdf` sha256 c83ecbf28c9895ef595c0ab953897eecb924af738c8d1a1d44f9ed4549930071.
4. Ctrl+P was pressed while the Copy cap dialog was still open. Cite `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` for (a).

## P2 — Failed copy still takes a use

1. In a context with remain > 0 (this run: device `56a77445-2a2c-4413-ab29-78805dcf0f3a`, remain 10), click Copy CSS in an environment where `navigator.clipboard.writeText` throws.
2. Toast: “Couldn't copy. Select the text and copy it by hand.” usageToday goes 0→1, remain 10→9, no cap dialog. evidence/px235-results.json `hunts[2]`.

## P2 — Badges vs CDN, locale, JSON-LD, blog, mobile, video

1. Network log on load includes fonts.googleapis.com and fonts.gstatic.com. Badges still say “Runs on your device.”
2. /es: lang=es, title/H1/Copy CSS in English. evidence/locale-es.png. /ar 404.
3. JSON-LD Offer price is only 4.99. Blog states 10 trial uses, not $1 / $4.99.
4. Viewport 320 → scrollWidth 329; 360 → 377.
5. youtube/video-flags.json and contact-sheet.jpg. Do not quote the title, title card, or end card; the listed `*_has_free` flags are true. JSON-LD name and uploadDate do not match YouTube 2026-09-30.

## Re-run

`node /workspace/deep/235-font-pairing-tool-work/scripts/px235.mjs`
