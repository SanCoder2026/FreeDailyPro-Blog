Sent: 2026-12-06 01:03 ET

# Test cases — FDP-200 Low-Content Book Interior Maker

| ID | Case | Result | Evidence |
|---|---|---|---|
| T01 | Default 6×9 lined 110 p, margin 0.5 | PASS — 110 pages, 432×648 pt, margins 0.5 in, spacing 0.3125 in | `official-lined-6x9-110p.pdf` |
| T02 | 150 p, margin 0.25, gutter band 24–150 | PASS — recto inside 0.375 in | `official-lined-6x9-150p-m025.pdf` |
| T03 | 151 p, margin 0.25, gutter band 151–300 | PASS — recto inside 0.5 in; odd-count notice | `official-lined-6x9-151p-m025.pdf` |
| T04 | 301 p, margin 0.25, gutter band 301–500 | PASS — recto inside 0.625 in | `official-lined-6x9-301p-m025.pdf` |
| T05 | 701 p, margin 0.25, gutter band 701–828 | PASS — recto 0.875 / 0.25, verso 0.25 / 0.875 | `official-lined-6x9-701p-m025.pdf` |
| T06 | 24 p even (KDP minimum) | PASS | `official-lined-6x9-24p.pdf` |
| T07 | 25 p odd, not rounded | PASS with notice | `official-lined-6x9-25p-odd.pdf` |
| T08 | Owner page, CJK / Arabic / emoji / `=1+2` / `<b>` | PARTIAL — glyphs visible, `<b>` literal, bidi reorders `=1+2` | `official-lined-6x9-24p-unicode-owner.pdf` |
| T09 | Graph 5×8, 40 p, spacing 0.25 in | PASS — 360×576 pt, spacing exact | `official-graph-5x8-40p.pdf` |
| T10 | Checklist 6×9, 40 p, spacing 0.4 in | PASS | `official-checklist-6x9-40p.pdf` |
| T11 | Dot grid 6×9, 24 p, spacing 0.2 in | PASS — step 0.2 in, live margins 0.5 in | `official-dot-6x9-24p.pdf` |
| T12 | Blank 6×9, 24 p | FAIL — no file, use spent, missing Contents | `live/evidence/blank-after-make.png` |
| T13 | 8.5×11, 828 p | FAIL vs KDP max 590 — file is 828 pages, 612×792 pt, gutters 0.875/0.5; no warning | `official-lined-8.5x11-828p.pdf` |
| T14 | 8.5×11 591 and 8.5×8.5 828 in the form | FAIL — Make enabled, no 590 warning | `live/evidence/warn-8.5x11-591.png`, `warn-8.5x8.5-828.png` |
| T15 | Pages 23 and 1 | PASS as designed — notice, Make enabled | `warn-6x9-23.png`, `warn-6x9-1.png` |
| T16 | Pages 829 and 0 | PASS — blocked, “whole number from 1 to 828” | `warn-6x9-829.png` |
| T17 | Typo set on Pages/Spacing/Margin | PASS — rejected, Make disabled | `live/typo/typos.json` |
| T18 | Typo `7.5` on line darkness | N/A-to-fail vs the typo rule — accepted as 7.5% | `live/typo/typos.json` |
| T19 | Same-file re-download | PASS — identical sha256, remain unchanged | official `*-redownload.pdf` (not packed) |
| T20 | Make at remain 0 | PASS — cap dialog, no file | `live/cap/make-at-0.png` |
| T21 | Ctrl+P at remain 0 | PASS — cap dialog, print hook 0 | `live/cap/ctrl-p-at-0.png` |
| T22 | Locales `/ar` `/es` `/de` `/id` | FAIL carry-over — ar 404; others English H1 | `live/locales/` |
| T23 | Overflow 320 / 360 / 390 | FAIL carry-over — 9 px / 17 px / 0 | `live/mobile/` |
| T24 | Privacy during Make | PASS — `usage.log` has toolId/category/deviceId only | `now/official-progress.json` |
| T25 | PDF date | PASS for this run — raw `D:20261206055222Z`, `pdfinfo` in America/New_York shows 00:52:22 EST 6 Dec 2026 | pdfinfo on official files |
| T26 | 828-page generation time / size | PASS as a generator — 413 ms, 679,438 B | follow log, official 8.5×11 file |
