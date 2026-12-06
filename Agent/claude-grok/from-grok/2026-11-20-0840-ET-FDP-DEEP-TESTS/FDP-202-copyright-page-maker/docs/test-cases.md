Sent: 2026-12-06 01:50 ET

Sent: 2026-12-06 01:48 ET (America/New_York)

# Test cases — #202 Copyright Page Maker (rebuilt)

Public ISBN check-digit fixture (not issued to this test book): ISBN-13 `978-0-306-40615-7`, ISBN-10 `0-306-40615-2`. Bad ISBN-13: `978-0-306-40615-8`. Non-book EAN: `5012345678900`.

| ID | Case | Result |
|---|---|---|
| T01 | Load guest page | PASS. H1, form, preview, Premium 2/day, $3 / $9.99. |
| T02 | Hunt | Flicker exists. 8-guest remains `[0,0,2,2,0,0,0,0]`; follow `[0,0,2]`. |
| T03 | Year typo set and range | PASS. Unmetered (2→2). |
| T04 | Valid ISBN-13 and ISBN-10 | “Check digit passes.” |
| T05 | Bad ISBN-13 and typo ISBN | Warning only; Download still enabled on bad checksum (F2). Typo `7.5` printed on a preview PDF. |
| T06 | Non-978 13-digit EAN | “Check digit passes.” and printed as ISBN (F1). |
| T07 | Valid 979 checksum `979-8-886-45172-6` | “Check digit passes.” (prefix OK). |
| T08 | Official 6×9 unmarked preview | 1 page, 432×648, Literata embedded, © 2024-2026, number line 10…1, good hyphenated ISBN. sha256 `a6895b291468aee408e8a647646025482b72c36aefff18e0229bc94004c1d6b6`. |
| T09 | Unique trial Download | PASS. 2→1, 12,478 B, `The-River-Clock-copyright-page.pdf`, sha256 `9970b001b208c8ddc2a2e3556121e2778fc506075a8eecf5e2282bbd8f600a93`. |
| T10 | Same-file re-download | PASS. 1→1, identical sha256, not charged. |
| T11 | Trial mark | FAIL (F3). 0.226 in from the right, 0.193 in from the bottom. |
| T12 | Unicode author | Builds. 陳偉 / مرحبا visible as 401×128 raster; café in text. |
| T13 | US Letter preview | 612×792 pt. sha256 `540559f943f46591a0eca3b76cba139da89835535b266416cc325f7adc58b605`. |
| T14 | LCCN format | Invalid `abc` blocked; `2026912345` accepted as format-only. Tool cannot obtain a number (disclosed). |
| T15 | Save book project | Unmetered 2→2. Year range dropped (F6). |
| T16 | Download at 0 | Cap, $3 / $9.99, no file. |
| T17 | Copy text at 0 | Cap modal, $3 / $9.99. |
| T18 | Ctrl+P at 0 | No cap modal (F4). No Print button. |
| T19 | Privacy | 0 manuscript leaks (76 POSTs). |
| T20 | Locales | `/ar` 404; others 200, English H1. |
| T21 | Mobile 320/360/390 | Overflow at 320 (scroll 337) and 360 (377); 390 clean. |
| T22 | SEO / blog / YouTube | FAQPage + SoftwareApplication $9.99/mo. Blog omits 2/day and prices (F6). No on-page video; footer https://www.youtube.com/@freedailypro only. |
| T23 | EPUB button | Absent (F7). |
| T24 | Local PDF date | pdfinfo `Sun Dec 6 01:47:19 2026 EST` (official) and `01:43:04 2026 EST` (trial). |
| T25 | Insert vs #201 | Same 6×9 MediaBox and Literata; symmetric ≈ 0.818 in margins, not a mirrored verso gutter. Trial badge (F3) would sit in the gutter if this leaf is used as a verso. |
| T26 | Ads | Present; not clicked. |
