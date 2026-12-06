Sent: 2026-12-06 01:03 ET

# Reproduce — FDP-200 Low-Content Book Interior Maker

Guest / fresh profile only. Do not use the testfreedailypro private window. Do not open Admin, payment or card flows; stop at email/Stripe. Professional pool flickers: if a context opens at 0, hunt a new one (up to ~8) for official downloads.

Base URL: https://www.freedailypro.com/tool/low-content-interior-maker

## F1 — Blank fails and spends a use

1. Open the tool with at least 1 Professional use remaining. Note the strip.
2. Page type: Blank. Trim: 6×9 in. Pages: 24. Make interior.
3. Expected after a fix: a 24-page 6×9 PDF, or a clear error and no use spent.
4. Live on 6 December 2026, 01:00 EST: remain 10→9, no Download button, console `Error: Can't embed page with missing Contents`. Screenshot: `live/evidence/blank-after-make.png`.

## F2 — 8.5×11 at 828 has no trim-max warning

1. Trim size: 8.5×11 in. Pages: 828 (and a second try at 591).
2. Observe notices and whether Make stays enabled. There is no 590-page warning.
3. With uses remaining, Make interior and Download PDF. The official file is `live/official/official-lined-8.5x11-828p.pdf` (828 pages, 612×792 pt, 679,438 B).
4. Compare with KDP’s table: 8.5×11 black ink / white paper is 24–590 pages (https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6).

## F3 — Trial badge vs 0.25 in and the verso gutter

1. Download any official lined file (for example `official-lined-6x9-150p-m025.pdf`, outside margin 0.25 in).
2. Render page 1 (recto) and page 2 (verso). The “Created with FreeDailyPro.com” pill is at the bottom-right of both pages.
3. Measure: the badge starts about 0.14 in from the bottom and outside edges. On page 2 the lines already stop 0.375 in from the right (gutter); the pill sits further right, in the gutter.
4. Renders: `analysis/renders/official-lined-6x9-150p-m025-p1.png` and `-p2.png`.

## F4 — Blog prices

1. Open https://www.freedailypro.com/blog/make-low-content-book-interior-pdf
2. Search for 10 uses, $1, $4.99. They are not there. The tool strip does show them.

## F5 — Hero, locales, overflow

1. Hero: “Ads-free unlimited usage” / “Ad-free unlimited use”; no Professional chip on this tool.
2. `/ar/tool/low-content-interior-maker` → 404. `/es/tool/low-content-interior-maker` → 200, English H1.
3. Viewport 320: document overflow 9 px. Viewport 360: 17 px. Viewport 390: 0. Screenshots in `live/mobile/`.

## F6 — Title leak and bidi

1. Check “First page says This book belongs to,” set title to `日記📚الميناء =1+2 <b>`, Make and Download (`official-lined-6x9-24p-unicode-owner.pdf`). Page 1 shows CJK, emoji and Arabic; `<b>` is literal; `=1+2` appears as `2+1=`.
2. Uncheck the owner box (do not clear the now-hidden title), set pages to 301, Make and Download. `pdfinfo` Title is still the previous string (`official-lined-6x9-301p-m025.pdf`).

## Cap and same-file (passing, for regression)

1. At remain 0, Make interior: cap dialog, no file, remain stays 0. Ctrl+P: cap dialog, hooked `window.print` count 0.
2. With uses: Make (10→9), Download (stays 9), Download again (stays 9, identical bytes). Change settings, Make (stay), Download (one further use).
