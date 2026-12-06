Sent: 2026-12-06 01:25 ET

Sent: 2026-12-06 01:24 ET (America/New_York)

# Test cases — #201 Book Interior Maker

Corpus sha256: official-river-clock.md `f35e2bad52f31ef647f449db2dd6e9d96bb80c5fe6881ce5a6954fbdeac13361`; load-80k.md `3b5986413bb07d675956eb6379813c3f49030d10890fdae36f77521f1513c211`; styled-chapter.docx `a03d931af3c76b923494b8c89ad6d17be22f44ed0027c7a165bb9c4086a0e8d6`.

| ID | Case | Result |
|---|---|---|
| T01 | Load guest page | PASS. H1 Book Interior Maker, Premium 2/day, $3 / $9.99, on-device badges. |
| T02 | Hunt 8 Premium guests | All remain 0, usageToday 2, distinct `:premium` scopes. First probe also 0. |
| T03 | Typo set on font size, spacing, margins | Invalid strings rejected, unmetered. `7.5` pt accepted. |
| T04 | Import official Markdown (3 `# ` chapters, 10,095 words) | 3 chapters, 10,082 words counted in the list (front matter tokens excluded from count). |
| T05 | Build 6×9 Literata KDP | 31 pages in 1,757 ms, remain 0→0. Starts 3,13,23. |
| T06 | Preview bytes vs MediaBox / gutters | 432×648 pt, no Trim/Bleed, recto 0.75 in, verso 0.5 in, fonts embedded. |
| T07 | pdftotext completeness | All chapter markers and 120 filler lines present. Non-Latin not in text layer. |
| T08 | Chapter-on-right blank | Page 22 blank, no Contents (F1). Page 23 “The Quay” recto. |
| T09 | Unicode / bidi | Accents, curly quotes, dashes, ellipsis in text. CJK/Arabic/emoji/Greek/Cyrillic visible as rasters. `=1+2` not reversed. |
| T10 | Times font | 25 pages, 63 `?` replacements, not-embedded warning. |
| T11 | US Letter build | 19 pages, 612×792 pt, trim warning, page-count fail < 24 (F2 wording). |
| T12 | Save book project | 453 B JSON, unmetered, suggested `The_River_Clock.book.json`. |
| T13 | Download at 0 | Cap, $3 / $9.99, no file. |
| T14 | Ctrl+P at 0 | No cap (F4). No Print button. |
| T15 | Unique Download / same-file | UNVERIFIED-GATED. |
| T16 | Trial mark / paid clean | UNVERIFIED-GATED. |
| T17 | 80k-word build | 192 pages, 6,314 ms, no freeze. Gutter check 0.75 vs 0.5 in at 192 pages. |
| T18 | DOCX styles / image / table | Heading 1 → title; bold/italic kept; image omitted; table text flattened (F7). |
| T19 | Privacy / network | 0 manuscript leaks. Drive stopped at Google sign-in. |
| T20 | Locales | `/ar` 404; other locales 200, English H1. |
| T21 | Mobile 320/360/390 | Overflow at 320 and 360; 390 clean. |
| T22 | SEO / blog / YouTube | FAQPage + SoftwareApplication $9.99/mo. Blog states 2/day, $3, $9.99, Download is the use. No on-page video; footer https://www.youtube.com/@freedailypro only. |
| T23 | EPUB button | Absent on the page (F8). |
| T24 | Local PDF date | Raw `D:20261206061903Z`; pdfinfo `Sun Dec 6 01:19:03 2026 EST`. |
| T25 | Hidden title leak | Not reproduced. Title field is “The River Clock” only. |
| T26 | Ads | Ad iframes present; not clicked. Placement not filed as a defect. |
