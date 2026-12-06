Sent: 2026-12-06 03:59 ET

Sent: 2026-12-06 03:58 ET (America/New_York)

# FDP-210 test cases — Print Cost and Royalty Calculator

| ID | Case | Result | Evidence |
|---|---|---|---|
| T01 | Desktop load, KDP preset defaults | PASS | `evidence/desktop-1-open.png` |
| T02 | 300 pp regular, $14.99 → $4.60 / $4.39 / $12.67 | PASS | `evidence/default-300.png`, official KDP example #1 |
| T03 | $450 upfront → 103 copies | PASS | live recover line |
| T04 | 300 pp large → $6.10 / $2.89 | PASS | `evidence/large-300.png` |
| T05 | Wholesale 55% at $14.99, cost $4.60 | PASS | engine; blog example 3 |
| T06 | Official 333 pp / $15 and Expanded 40% | PASS engine; no ED preset | `analysis/offline-royalty.json` |
| T07 | 24 / 110 flat $2.30; 111 = $2.33 | PASS | live |
| T08 | 23 pages warning; 829 max warning | PASS | `evidence/pages-23.png` |
| T09 | $9.98 → 50% / $0.39; $9.99 → 60% / $1.39 | PASS | `evidence/price-9.98.png`, `price-9.99.png` |
| T10 | Table at list $12, $9 row $0.80 vs real −$0.10 | FAIL | `evidence/table-trap-12.png` |
| T11 | Break-even $7.67 vs true min $9.20 | FAIL | Firefox / default body |
| T12 | Price-for-$3 on a short book ($8.84 at 60%) | FAIL | live need $8.84 at 110 pp |
| T13 | Typo set on pages | PASS — all rejected | `analysis/typo.json` |
| T14 | Typo set on price (`1e9`, `9,99`, …) | PARTIAL | `1e9` computed with $250 warning; `9,99` correct |
| T15 | Copy at remain 0 | PASS — cap, no usage.log | `evidence/copy-after.png` |
| T16 | Save at remain 0 | FAIL vs cap-at-0 rule; file saved | `official/book.book.json` |
| T17 | Ctrl+P at 0 | FAIL — no cap | `evidence/ctrl-p.png` |
| T18 | Copy 10→9 / same-visit recopy | UNVERIFIED-GATED | all hunts at 0 |
| T19 | Privacy (figures not in POSTs) | PASS | `analysis/privacy-posts.json` |
| T20 | Blog examples 1–3 | PASS | cites/blog-royalty-extract.txt |
| T21 | Blog 80k word-count section | FAIL — stale vs #206 | same post |
| T22 | SEO / JSON-LD / hreflang | PARTIAL | playwright-summary.seo |
| T23 | YouTube walkthrough | FAIL | channel footer only |
| T24 | Mobile 320 / 360 / 390 | PARTIAL | `evidence/mobile-*.png` |
| T25 | Locales es / fr / ar | PARTIAL | `evidence/locale-*.png` |
| T26 | axe desktop / 390 | PASS | 0 violations |
| T27 | Firefox load and defaults | PASS | `evidence/browser-firefox.png` |
| T28 | Kindlepreneur / official KDP calculator completeness | PARTIAL | `cites/kindlepreneur-kdp-royalty.html` |
