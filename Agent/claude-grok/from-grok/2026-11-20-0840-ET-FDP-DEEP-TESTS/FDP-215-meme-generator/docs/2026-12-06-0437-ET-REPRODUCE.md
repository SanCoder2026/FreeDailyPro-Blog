Sent: 2026-12-06 04:38 ET

Sent: 2026-12-06 04:37 ET (America/New_York)

# FDP-215 reproduce steps — Meme Generator

Guest only. Open https://www.freedailypro.com/tool/meme-generator in a fresh profile with service workers blocked. Do not complete payment, do not use Admin, do not click ads.

## P1 — Ctrl+P at 0 and $1 print-guard

1. Open the tool when the strip reads “Trial: 2 uses/day · 0 remaining today.” Confirm `usage.check` returns `allowed: false`, `limit: 2`, `tier: "premium"`.
2. Drop a still image and click **Download Meme**. Expected (already true): cap dialog, 2 Premium trial uses, Day Pass $3, monthly $9.99, no file.
3. Press Ctrl+P. Current: no cap dialog. Print preview / Playwright `page.pdf` shows only “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.”
4. Expected: the same cap dialog as Download; any print-guard string on a Premium tool must quote **$3**, not $1.

Evidence: `evidence/download.png`, `evidence/ctrl-p.png`, `official/playwright-print-css-layout.pdf` (sha256 `4805e3d537ea66c415f217b9b1b87bb4f1330f47d5d209f812001cd0b634c7fc`), `analysis/print-guard-snippet.txt`, `now/desktop-1-usage.json`.

## P1 — YouTube copy

1. Open https://www.youtube.com/watch?v=iWPx1v6eR_Y.
2. Current title and description are recorded in `cites/youtube-iWPx1v6eR_Y-description.txt` and flagged in tools.csv (`video_title_has_free` = y).
3. The description talks about daily uses with no account and does not mention 2 uses/day or $3 / $9.99.
4. Expected: 2 trial uses/day and the Premium prices, without the banned marketing word in the title or description.

## Official PNG (still to capture)

When remain ≥ 1:

1. Drop `corpus/photo-800x600.png`, set top/bottom text, click Download Meme.
2. Expected: `meme.png` at 800×600 (or the source size), Anton or fallback outline, captions clear of the trial badge in the top-right and bottom-right.
3. Download the same file again in that visit — a second charge is a bug.

## Layout already covered offline

`scripts/layout-test.mjs` against `memeLayout.ts`: 9/9 PASS (uppercase Latin, empty top omitted, long wrap/shrink, CJK / Arabic / emoji kept, badge reserve). Live canvas: `evidence/canvas-cjk-rtl-long.png`.
