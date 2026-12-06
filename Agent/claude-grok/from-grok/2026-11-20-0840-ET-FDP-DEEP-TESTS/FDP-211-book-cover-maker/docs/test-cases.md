Sent: 2026-12-06 04:06 ET

Sent: 2026-12-06 04:06 ET (America/New_York)

# FDP-211 test cases — Book Cover Maker

| ID | Case | Result | Evidence |
|---|---|---|---|
| T01 | Default 200 pp 6×9 white wrap | PASS — 12.700 × 9.250, spine 0.450, 3811×2775 at 300 dpi | `evidence/default-200.png`, `official/default-200-facts.json` |
| T02 | 300 pp 6×9 white vs #207 | PASS — 12.926 × 9.250, 0.676, 3878×2775 | `evidence/pages-300.png` |
| T03 | Paper factors vs G201953020 | PASS — 0.002252 / 0.0025 / 0.002252 / 0.002347 | `analysis/offline-cover.json`, `cites/kdp-G201953020-live.html` |
| T04 | Lulu 300 pp 6×9 | FAIL — tool 0.676 vs official 0.736 | `evidence/lulu-300.png` |
| T05 | 78 vs 79 spine-text warning | PARTIAL — 78 warns; 79 silent; text already off at 0.25 in | `evidence/pages-79.png` |
| T06 | 672 pp at 8.5×11 white | FAIL — no max warning; live max 590 | `evidence/pages-672-8511.png` |
| T07 | Barcode 2 × 1.2 in, lower right, 0.25 in inset | PASS (engine) | `analysis/offline-cover.json` |
| T08 | Trial mark vs trim / safe | FAIL (code-level) — 0.069 in inside front trim | `analysis/offline-cover.json` |
| T09 | Typo set on pages and trim | PARTIAL — silent coerce | `analysis/typo.json`, `evidence/typo-pages-*.png` |
| T10 | HEIC rejected; tiny PNG no warning; transparent PNG accepted | PARTIAL | `evidence/upload-*.png` |
| T11 | Long title / CJK / RTL / emoji | PASS — layout held, no crash | `evidence/long-title.png`, `evidence/rtl-cjk-emoji.png` |
| T12 | PDF at 0 remaining | PASS — cap dialog, no usage.log | `evidence/download-pdf.png` |
| T13 | Save book project at 0 | Unmetered; `coverWrap` null | `official/book.book.json` |
| T14 | Ctrl+P at 0 | FAIL — no cap | `evidence/ctrl-p.png` |
| T15 | Privacy, no art or title in POSTs | PASS | `analysis/privacy-posts.json` |
| T16 | Sibling blog 220 pp 5.5×8.5 premium color | PASS — 0.516 / 11.766 / 8.75 / 3530×2625 | `cites/blog-spine.html` |
| T17 | Locales es / fr / ar | PARTIAL — 200 / 200 / 404; English body | `evidence/locale-*.png` |
| T18 | Mobile 320 / 360 / 390 | PARTIAL — 9 / 17 / 0 px | `evidence/mobile-*.png` |
| T19 | axe desktop and 390 | PASS — 0 violations | `analysis/playwright-summary.json` |
| T20 | YouTube walkthrough | FAIL — footer channel only | live page |
| T21 | Official PDF MediaBox / CMYK / fonts / mark | UNVERIFIED-GATED | `analysis/official-from-fr.json` |
| T22 | 2→1 charge and same-file re-download | UNVERIFIED-GATED | hunts all at 0 |

Scripts: `scripts/px211.js`, `scripts/analyze-offline.mjs`, `scripts/official-from-fr.js`.
