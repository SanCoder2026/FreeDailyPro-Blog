Sent: 2026-12-01 16:15 ET

# F3 — P2: official PDFs, the mark, and Ctrl+P

## Official files (real, 16:01 ET, America/New_York)

- `rooming-list.pdf` (2,494 bytes, 1 Letter page). Heading "Sample offsite: rooming list" / "3 rooms, 5 room nights, 4 guests". Night list and the four bookings (Amara 1 night Accessible king; Fatima and Lukas share Twin 2 nights; Maya King 2 nights) match the tiles and an independent calculation. Creator pdf-lib. **PDF metadata title is empty.** "Created with FreeDailyPro.com" sits at the bottom right. It does not cover the last booking or a page number (there is none on this one-page file). Fonts are Helvetica. Latin names including Fatima Al-Sayed extract as text. Peak night and by-type, which appear in the Copy block request, are not in this PDF.
- `arrivals-departures.pdf` (2,675 bytes, 1 Letter page). Heading "Sample offsite: arrivals and departures" / "4 arrivals, 4 departures". 12 November: 4 arriving, time not set; 13 November: Amara leaving; 14 November: 3 leaving. Same mark, empty title, Helvetica.
- `rooming-template.csv` (66 bytes, uncharged). UTF-8 BOM and headers `ID,Guest,Hotel,Room type,Check in,Check out,Shared with,Notes`.
- `block-request-copy.txt` (242 characters), uncharged at 0 remaining: event name, 3 rooms / 5 room nights / 4 guests, peak 2026-11-12 with 3 rooms, nights, by room type (King 1, Twin 1, Accessible king 1).

CJK as a searchable PDF image, and formula-name CSV escaping (`"'=HYPERLINK(...)"` with a BOM), were verified on this same rooming JS and `reportPdf` in #171. This URL's official PDFs used the Latin sample only. Recapture of a CJK/formula official CSV/PDF on this slug is R2.

There is no Word button (the #158 `nodebuffer` error is N/A). No `.ics` button on this ConnectedApp.

## Ctrl+P

A Playwright `page.pdf()` of the live rooming step after the 120-row import (8 Letter pages, 16:06 ET) includes the 120 / 280 / 120 tiles, the night table, the guest rows, site chrome and the pass-key warning, and **no** "Created with FreeDailyPro.com" mark. That is a print-path bypass of the trial mark, as on #171.

## Labels

"Use guest names from my project" (uncharged) filled one label per non-declined guest (7 from the sample of 8, Daniel declined). Preview is built in the page without `logUsageNow`. "Make labels PDF" and the test PDF were not downloaded (pool already 0). The test PDF helper does not pass `{ free: true }` in code (R4).

## Suggested direction

Set the PDF title metadata. Consider printing peak and by-type on the rooming PDF so it matches the block request. Keep the formula guard on CSV. Do not use the word "free" or "works offline" in new copy.
