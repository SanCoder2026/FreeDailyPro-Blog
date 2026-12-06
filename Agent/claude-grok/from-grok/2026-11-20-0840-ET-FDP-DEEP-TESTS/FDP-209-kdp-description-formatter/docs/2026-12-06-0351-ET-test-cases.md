Sent: 2026-12-06 03:52 ET

Sent: 2026-12-06 03:51 ET (America/New_York)

# FDP-209 test cases — Book Description HTML Formatter

| ID | Case | Result | Evidence |
|---|---|---|---|
| T01 | Desktop load, H1, modes, heading select | PASS | `evidence/desktop-1-open.png` |
| T02 | Harbor Falls example; preview matches HTML | PASS | `official/firefox-sample-harbor-falls.html`, `evidence/desktop-1-sample.png` |
| T03 | Official tags vs G201189630 (12 tags) | PASS on core 12; `<strong>` extra | `cites/kdp-G201189630-extract.txt`, `src/kdpDescription.ts` |
| T04 | KDP count includes tags (`test` 4, `<b>test</b>` 11) | PASS | `analysis/offline-clean.json` |
| T05 | 3,999 / 4,000 / 4,001 with markup | PASS | `evidence/limit-*.png` |
| T06 | Nested lists in plain text | PARTIAL — flattened | offline `text-nested-lists-flat` |
| T07 | Soft `<br>`, `<ol>`, heading size h4–h6 | PASS | offline |
| T08 | Smart quotes, em dash, CJK, RTL | PASS | `evidence/unicode-rtl-cjk.png` |
| T09 | Unicode emoji warning | FAIL | `evidence/xss-emoji.png` |
| T10 | URL / javascript: link warning and strip | PASS | live xss-jsurl |
| T11 | script / style / on* / img / svg / iframe | PASS (no execution) | `analysis/xss-live.json`, `evidence/xss-*.png` |
| T12 | Word / mso paste | PASS | `evidence/xss-mso.png` |
| T13 | `<br><br>` before a tag in clean mode | FAIL | `evidence/xss-brbr.png` |
| T14 | h2→h4, div→p, attributes stripped | PASS | offline + live changes box |
| T15 | Raw tags in plain-text mode escaped | PASS | offline |
| T16 | Numeric typo set | N/A | no numeric fields |
| T17 | Copy HTML at remain 0 | PASS — cap, no usage.log | `evidence/copy-after.png` |
| T18 | Second Copy same visit at 0 | PASS — cap again, still no log | playwright-summary |
| T19 | Hand copy from HTML block at 0 | PASS — cap | `evidence/hand-copy-pre.png` |
| T20 | Ctrl+P at 0 | FAIL — no cap | `evidence/ctrl-p-isolated.png` |
| T21 | 10→9 Copy / same-visit uncharged recopy | UNVERIFIED-GATED | Firefox had 10; Copy not clicked |
| T22 | Privacy: description not in POSTs | PASS | `analysis/privacy-posts.json` |
| T23 | FAQ / blog examples vs live | PARTIAL | `cites/blog-kdp-description.html` |
| T24 | SEO / JSON-LD / hreflang | PARTIAL | playwright-summary.seo |
| T25 | YouTube walkthrough | FAIL | footer channel only |
| T26 | Mobile 320 / 360 / 390 | PARTIAL | `evidence/mobile-*.png` |
| T27 | Locales es / fr / ar | PARTIAL | `evidence/locale-*.png` |
| T28 | axe desktop / 390 | PARTIAL | 390 clean; one earlier desktop contrast |
| T29 | Firefox load | PASS | `evidence/browser-firefox.png` |
| T30 | Kindlepreneur / Author Central comparison | PARTIAL — complementary | `cites/kindlepreneur.html` |
