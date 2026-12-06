Sent: 2026-12-06 07:12 ET

# REPRODUCE — #233 Social Post and Carousel Maker

Sent: 2026-12-06 07:10 ET (America/New_York)

Guest Chrome (Playwright Chromium) and Firefox. No sign-in, no card, no posts.

## P1 — Full-resolution preview at 0

1. Open https://www.freedailypro.com/tool/social-carousel-maker in a guest profile when the Premium pool is at 0 remaining (strip: “Trial: 2 uses/day · 0 remaining today”).
2. Wait for the default three-slide preview. Do not click PDF, PNG ZIP, or This slide as PNG.
3. In DevTools, `document.querySelector('[data-testid="sc-canvas"]').width` is 1080 and `.height` is 1350 (default Instagram/Facebook portrait). `toDataURL('image/png')` yields a full-size PNG.
4. Evidence: evidence/preview-at0-default.png (sha256 1d985ca8ff3fe0f5515c0d396d56405f1ef698b6966256cedafb39b77c1f9932), device `1b341b35-6199-4301-b2fc-43ff6307c885`, usage.check remain 0 / limit 2 / tier premium.
5. Click PDF (LinkedIn): cap dialog ($3 / $9.99), no file, no “Downloaded” toast. Repeat for PNG ZIP and This slide as PNG. evidence/pdf-at0.png.

## P1 — Cross-tool (a) and (b)

1. Same session at remain 0.
2. Inspect `document.styleSheets` / inline style: `@media print` body copy is “Get a $1 day pass at freedailypro.com to print this.” It must quote $3 on Premium.
3. Playwright `page.pdf` is replaced by that stylesheet (evidence/playwright-print-at0.pdf sha256 a8aa0af6b3cbee914d922f22848f77ddf25ef1146ae41ae3ffb40534e7b1c556).
4. Ctrl+P in this run was pressed while the PNG cap dialog was still open, so a dedicated Ctrl+P paywall was not isolated. Cite consolidated list `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`.

## P2 — Overlay typo set

1. Label “Dark overlay for photo slides (0.1 to 0.85)”.
2. Enter and blur: `4.200` → 0.85; `1e9` → 0.85; `10-20` → 0.85; `49,99` → 0.85; `-1` → 0.1; `7.5` → 0.85; `0.4` → 0.4.
3. analysis/typo-overlay.json; evidence/px233-results.json `typo`.

## P2 — Locale, JSON-LD, mobile, axe, missing blog/video

1. Open /es: `lang="es"`, title and H1 and “PDF (LinkedIn)” stay English. evidence/locale-es.png. HEAD: /fr /de /pt /hi 200; /ar 404. hreflang: en, es, x-default only.
2. JSON-LD SoftwareApplication Offer price is only 9.99 (live/jsonld/block-2.json).
3. Viewport 320 → scrollWidth 329; 360 → 377; 390 exact. evidence/mobile-320.png.
4. axe desktop: 0 violations. axe at 390: `aria-required-children` critical on the slides `tablist` (Add slide is inside it).
5. https://www.freedailypro.com/blog/social-carousel-maker → 404. No YouTube embed.

## Re-run

`node /workspace/deep/233-social-carousel-maker-work/scripts/px233.mjs` (Playwright + axe-core from /workspace/deep/tools-env).
