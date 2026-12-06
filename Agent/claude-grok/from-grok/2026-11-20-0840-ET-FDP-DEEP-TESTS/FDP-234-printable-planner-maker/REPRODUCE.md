Sent: 2026-12-06 07:16 ET

# REPRODUCE — #234 Printable Planner and Calendar Maker

Sent: 2026-12-06 07:15 ET (America/New_York)

Guest Chrome (Playwright Chromium) and Firefox. No sign-in, no card.

## P1 — Cross-tool (a) and (b)

1. Open https://www.freedailypro.com/tool/printable-planner-maker in a guest profile when the Premium pool is at 0 remaining (strip: “Trial: 2 uses/day · 0 remaining today”).
2. Inspect inline style: `@media print` body copy is “Get a $1 day pass at freedailypro.com to print this.” It must quote $3 on Premium.
3. Playwright `page.pdf` is replaced by that stylesheet (evidence/playwright-print-at0.pdf sha256 45b66c3dd401652135b85bb47adcb9c953714fba95b46931ee5c1749a96b4ac6).
4. Ctrl+P in this run was pressed while the Download cap dialog was still open, so a dedicated Ctrl+P paywall was not isolated. Cite consolidated list `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`.

## P2 — Results at 0 (not full-res)

1. Same session at remain 0. Do not click Download PDF.
2. A sample table for January 2027 and “This planner will have 12 pages.” are visible. Device `79a93d25-adf4-419f-9802-b7d3345b76d8`. evidence/desktop-loaded.png.
3. Click Download PDF: cap dialog ($3 / $9.99), no file, no “Planner downloaded” toast. evidence/download-at0.png sha256 2ece8a03117f4138fd1486319cc6d424a01f41e37f26e366d29449af50c8c77e.

## P2 — Monday-start sample

1. Set “Week starts on” to Monday.
2. The grid places 1 Jan 2027 in the fifth cell (Friday in a Monday-start week — correct), but headers stay S M T W T F S and the caption still says “Sunday-start preview.” evidence/monday-start-preview.png sha256 c8934fa2cf7cc9a231f8bcbb606b5052c8bb3acf4a1f71823baa5b698a5ad4eb.

## P2 — Typo set

1. “How many months (1 to 24)”: `4.200`→4, `1e9`→24, `10-20`→10, `49,99`→24, `-1`→1, `7.5`→8.
2. Year: `1e9`→2100; values below 2000 clamp to 2000.
3. Teacher “Number of weeks”: `1e9`→52 (53 pages with roster). Students: `1e9`→40.
4. analysis/typo-numeric.json; evidence/px234-results.json.

## P2 — Locale, JSON-LD, mobile, missing blog/video

1. Open /es: `lang="es"`, title, H1 and “Download PDF” stay English. evidence/locale-es.png. HEAD: /fr /de /pt /hi 200; /ar 404.
2. JSON-LD SoftwareApplication Offer price is only 9.99 (live/jsonld/block-2.json).
3. Viewport 320 → scrollWidth 329; 360 → 377; 390 exact. evidence/mobile-320.png.
4. https://www.freedailypro.com/blog/printable-planner-maker → 404. No YouTube embed.

## Re-run

`node /workspace/deep/234-printable-planner-maker-work/scripts/px234.mjs` (Playwright + axe-core from /workspace/deep/tools-env).
