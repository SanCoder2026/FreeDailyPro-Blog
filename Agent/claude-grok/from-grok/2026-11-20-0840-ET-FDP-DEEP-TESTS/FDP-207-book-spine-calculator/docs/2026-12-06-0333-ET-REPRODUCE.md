Sent: 2026-12-06 03:33 ET

Sent: 2026-12-06 03:33 ET (America/New_York)

# FDP-207 Book Spine and Cover Size Calculator — reproduce

Live URL: https://www.freedailypro.com/tool/book-spine-calculator
All times America/New_York. Guest profile, `serviceWorkers: 'block'`. No Admin, no payment, no ad clicks.

Scripts: `scripts/px207.js` (main guest pass), `scripts/px207-followup.js` (Lulu/Ingram, min pages, cap on Copy/PNG/SVG, Save, `usage.check`).

    NODE_PATH=/workspace/deep/tools-env/node_modules TZ=America/New_York node scripts/px207.js
    NODE_PATH=/workspace/deep/tools-env/node_modules TZ=America/New_York node scripts/px207-followup.js

## GATED open at 0

1. Open a fresh browser context (no shared profile).
2. Go to the live URL.
3. Read the trial strip and `localStorage.fdp-usage-v1`, and the `usage.check` response.

Expected if the pool is exhausted: “Trial: 10 uses/day · 0 remaining today”, `allowed: false`, `usageToday: 10`, `limit: 10`, `tier: "professional"`.

Recorded 6 Dec 2026 (UTC day `2026-12-6`):

- desktop-1 deviceId `e336a0c6-e730-450f-86f5-8a8875782183`
- follow-up deviceId `c5d6224e-37b9-436a-be6b-364610ff44e6`
- `usage.check` body: `{"allowed":false,"usageToday":10,"limit":10,"isPro":false,"isAdmin":false,"tier":"professional"}`

Do not run a long hunt. If the first guest is at 0, record GATED and continue product checks that do not need a use.

## P1 — Lulu spine short by ~0.06 in

1. Platform: Lulu. Trim: 6 × 9 in. Pages: 300. Paper: black and white, white (thickness stays 0.002252, allowance 0).
2. Read spine width and full cover size.

Live: spine **0.676 in**, wrap **12.926 × 9.250 in**.
Lulu official `(300 / 444) + 0.06` = **0.7357 in**, wrap **12.986 × 9.250 in**.
Evidence: `evidence/lulu-300.png`, `cites/lulu-spine-width.html`.

## P1 — no per-trim max warning

1. Platform: Amazon KDP. Paper: white. Trim: 8.5 × 11 in. Pages: 672.
2. Confirm spine 1.513 in, wrap 18.763 × 11.250, pixels 5629 × 3375, and no “prints at most” warning.
3. Repeat at trim 8.5 × 8.5, 600 pages: spine 1.351 in, no max warning.

Live KDP G201857950: those trims max 590 pages on white paper.
Evidence: `evidence/max-8511-672.png`, `evidence/max-8585-600.png`, `cites/kdp-G201857950.txt`.

Paper-type min still works: 23 pages at 6 × 9 white warns “at least 24 pages… cannot be printed”; 24 does not.

## P1 — spine text silent at 79

1. Platform: Amazon KDP, 6 × 9, white.
2. Pages 78: warning “Under 79 pages the platform does not allow text on the spine…” Spine 0.176 in.
3. Pages 79: no that warning. Spine 0.178 in.
4. Pages 80: no that warning. Spine 0.180 in.

KDP G201953020 also says “more than 79 pages” and Cover Creator / Studio 80. Quotes: `cites/kdp-spine-text-79-quotes.txt`. Evidence: `evidence/pages-78-warning.png`, `evidence/pages-79.png`.

## P1 — trial mark in the unsafe zone (code; official PDF GATED)

1. When remain ≥ 1, download Cover template (PDF, true size) at the default 300-page 6 × 9 white size.
2. Confirm page size 12.9256 × 9.25 in (or the UI 12.926 × 9.250).
3. Locate “Created with FreeDailyPro.com” at the bottom-right. Measure from the media edge (expected margin 14 pt ≈ 0.194 in) and from the front trim (bleed 0.125 in → about 0.069 in inside the trim). KDP unsafe zone is 0.25 in inside the trim.

Until a guest has a remaining use, rely on `analysis/badge-geometry.json`. Do not treat this as measured on an official file.

## Cap dialog at 0 (PASS for Copy / PDF / PNG / SVG)

At remain 0, click Cover template (PDF), Copy numbers, Template (PNG), and Layout (SVG), one at a time, dismissing the dialog in between. Each opens “You’ve used today’s trial uses” with $4.99 monthly and $1 Day Pass. Evidence: `evidence/cap-pdf-at-0.png`, `evidence/cap-copy-at-0.png`, `evidence/cap-png-at-0.png`, `evidence/cap-svg-at-0.png`.

## Save unmetered at 0

1. At remain 0, click Save book project.
2. A `book.book.json` downloads. Remain stays 0. No `usage.log` POST. No cap dialog.

Recorded file: 953 bytes, sha256 `f6fd3d3b5a43a24d31582d29cc7f57be3fa0eb12e5c2757607bdaa3230b5d90c`, pages 300, platform kdp, `coverWrap.spineIn` 0.6756, `widthIn` 12.9256, `heightIn` 9.25, pixels 3878 × 2775. Evidence: `official/book.book.json`, `evidence/save-at-0.png`.

## Ctrl+P not capped

At remain 0, dispatch `keydown` with ctrl/meta+P and `beforeprint`. No cap dialog. No Print button on the page. Evidence: `evidence/ctrlp.png`, `now/run.json` `print.ctrlP`.

## Blog examples (PASS)

1. Open `/blog/calculate-book-spine-and-wrap-cover-size`.
2. 220 pages, 5.5 × 8.5 in, premium color: spine about 0.516 in (13.1 mm), width about 11.766 in, height 8.75 in, 3530 × 2625 px. Live tool matches (0.516 / 11.766 / 8.750).
3. 60 pages, standard color: spine near 0.135 in, under-79 warning. Live tool 0.135 with the warning.

## #206 consistency (PASS on factors)

Set this tool to 234 pages, 6 × 9, white: 0.527 in ( #206 showed 0.53 ). Cream: 0.585 in ( #206 showed 0.58 ). Same `bookSpine` module. Evidence: `evidence/compare-206-234.png`, `evidence/compare-206-234-cream.png`.

## Typos (PASS)

Set `#sp-pages` with a native value setter (not Playwright `fill`) to `4.200`, `1e9`, `10-20`, `49,99`, `-1`, `7.5`, `0`. Each is rejected (whole-number, above 2000, or not a number). See `analysis/typo.json`.

## Locales and mobile

- `/es/tool/book-spine-calculator` and `/fr/...`: 200, `lang` set, H1 and body English.
- `/ar/tool/book-spine-calculator`: 404, “Hmm, we couldn't find that page.”
- 320 / 360 / 390: result still 0.676 / 12.926; overflow 9 / 17 / 0 px.

## Retest when remain ≥ 1 (blocked in this pack)

1. Fresh guest with remain ≥ 1 (do not hunt past a handful of contexts if all open at 0).
2. One unique PDF (or PNG) download: expect a single `usage.log` and remain N → N−1. Watch for a second `usage.log` from ToolPage after `logUsageNow()`.
3. Same-file re-download in the same visit: remain must not drop again.
4. A second unique export in a new visit: one use.
5. Measure official PDF page size and trial-mark distance vs 0.125 in bleed and 0.25 in unsafe zone.
