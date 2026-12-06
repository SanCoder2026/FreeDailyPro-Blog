Sent: 2026-12-06 04:06 ET

Sent: 2026-12-06 04:06 ET (America/New_York)

# FDP-211 reproduce — Book Cover Maker

Guest only. Do not sign in, do not complete a payment, do not click ads, do not call an admin API.

## Live wrap figures (unmetered to read)

1. Open https://www.freedailypro.com/tool/book-cover-maker in a fresh guest profile (`serviceWorkers: 'block'` is fine).
2. Defaults: platform KDP, 6×9, 200 pages, white. Facts should read **Full cover 12.700 x 9.250 in · Spine 0.450 in · 3811 x 2775 px at 300 dpi**. Screenshot: `evidence/default-200.png`.
3. Set pages to 300. Facts should read **12.926 x 9.250 · Spine 0.676 · 3878 x 2775**, matching #207. `evidence/pages-300.png`.
4. Switch platform to Lulu, leave 300 and 6×9. The tool still shows **0.676 / 12.926**. Official Lulu is 0.736 / 12.986. `evidence/lulu-300.png`.
5. KDP, 78 pages: warning “Under 79 pages…”. 79 pages: that warning is gone; odd-page and narrow-spine notes remain. `evidence/pages-79.png`.
6. Trim 8.5×11, 672 pages, white: a wrap is shown and there is no cannot-be-printed warning. `evidence/pages-672-8511.png`.
7. Typo the pages field with `4.200`, `1e9`, `10-20`, `49,99`, `-1`, `7.5`. They coerce as in the report. Screenshots under `evidence/typo-pages-*.png`.

## Uploads and privacy

8. Choose a `.heic` for “Cover art for the front”. Toast: “Use a PNG, JPG or WebP picture.” `evidence/upload-heic.png`.
9. Choose `corpus/tiny-8x8.png`. It is accepted with no low-res warning. `evidence/upload-tiny.png`.
10. A transparent PNG is accepted. `evidence/upload-transparent.png`.
11. Watch network POSTs: title and image bytes must not leave the device.

## Charging and cap

12. At 0 remaining, click Full wrap PDF. The cap dialog should open (“downloading needs a pass”, 2 Premium trial uses, $3 / $9.99). `evidence/download-pdf.png`. No `usage.log`.
13. Click Save book project at 0. A `*.book.json` downloads and the cap stays closed. This pack’s file is `official/book.book.json`.
14. Ctrl+P at 0 did not open the cap in this test. `evidence/ctrl-p.png`.
15. If a guest window shows remain ≥ 1, take Full wrap PDF, Full wrap PNG, Front cover PNG and the ZIP in that same visit (later downloads in the visit are intended to be unmetered). Then measure MediaBox (should be wrap inches × 72 pt), pixel size (≥ 300 dpi), colour space (source is RGB JPEG), fonts, and the distance of any “Created with FreeDailyPro.com” mark from the front trim. This run’s official exports were UNVERIFIED-GATED.

## Locales and mobile

16. `/es/tool/book-cover-maker` and `/fr/tool/book-cover-maker`: 200, chrome translated, English H1 and body, same 12.700 facts. `/ar/tool/book-cover-maker`: 404.
17. Viewport 320 / 360 / 390: `evidence/mobile-*.png`. Overflow 9 px / 17 px / 0.

## Offline replay

`scripts/analyze-offline.mjs` (after rewriting `@/` imports) should pass 20/21, failing only `spine-text-allowed-79` because 79 pages of white paper is still under the 0.25 in text floor. Output: `analysis/offline-cover.json`.
