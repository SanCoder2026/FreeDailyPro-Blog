Sent: 2026-12-01 15:01 ET

# F3 — P2: official PDF/CSV, the mark, and Ctrl+P

## Official files (real, 14:51 ET)

- `rooming-list.pdf` (141,022 bytes, 1 Letter page). Heading "Sample offsite: rooming list" / "5 rooms, 9 room nights, 6 guests" after two added rooms. Night list and the six bookings match the tiles. PDF metadata **title is empty** (creator pdf-lib). "Created with FreeDailyPro.com" is a bottom-right pill at y≈762 on a 792-pt page; the last booking is at y≈334–349. It does not cover the last row, the night table or a page number.
- CJK `東京 花子` is a readable image in the PDF (not search text) and plain text in the CSV.
- Formula guest is escaped in the CSV as `"'=HYPERLINK(""http://evil.example"",""x"")"` with a UTF-8 BOM and computed Nights as numbers. In the PDF the name is raw `=HYPERLINK(...)`.
- Arabic and accented names are text in the CSV; on-page HTML shows them.
- Re-download `rooming-list-redownload.pdf` is the same layout (metadata timestamps differ) and **cost a second use** (8→7).

CSV template (`rooming-template.csv`) is uncharged and is `ID,Guest,Hotel,Room type,Check in,Check out,Shared with,Notes` with a BOM. The data export omits the ID column and adds a Nights column.

Copy block request (after a successful clipboard write) is plain text: event name, room / room-night / guest totals, peak night, rooms needed each night, by room type. It matched the sample (3 rooms, 5 room nights, 4 guests).

## Ctrl+P

A print of the live page (8 rooms / 21 room nights during the maths case) produced three Letter pages with the tiles, warnings, the full list and the pass-key warning, and **no** "Created with FreeDailyPro.com" mark.

## Suggested direction

Set the PDF title metadata. Keep the formula guard on CSV. Re-download charging is a policy question. Do not use the word "free" or "works offline" in new copy.
