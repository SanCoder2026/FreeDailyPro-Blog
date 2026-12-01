Sent: 2026-12-01 14:24 ET

# F3 — P2 — Formats, non-Latin text and long output

There is no official Excel or Word button, so the #158 `nodebuffer` error is **N/A**. There is no CSV import.

## Sim-module CSV (`live/sim/sim-order.csv`)

UTF-8 BOM, CRLF, headers Item, Size, Quantity, Unit cost, Line cost. Sized items are one row per size; unsized items have a blank Size. Numbers are stored as numbers in the text (8, 2.5, 262.5). A name starting with `=` is prefixed with an apostrophe (`'=HYPERLINK(...)`). CJK `東京 シャツ` and Arabic `نور` are present as text. This is not a trial download.

## Sim-module PDF (`live/sim/sim-order.pdf`, reportPdf, 1 page)

Title in the file is the event name plus ": merchandise order"; PDF metadata title is empty; footer is the event name; Helvetica for Latin. CJK and Arabic are drawn as images beside the remaining ": 12 ($8.00 …)" line (readable, not dropped). No "Created with FreeDailyPro.com" mark in the sim file (the mark, if any, is added by the gated download path and is UNVERIFIED-GATED). Totals 242 units, $1,258.50 match the independent sum of the fixture rows.

## Ctrl+P (real, 2 pages, at 0 remaining)

Prints the on-screen sheet: 3 people from the guest list, Order 4 ($32.00) with S 1 · M 1 · L 1 · XL 1, tote "Order 100 ($250.00), 96 more than the 4 needed", 104 units, $282.00, surplus $240.00, project bar and pass-key warning, plus site chrome and the trial strip. Totals sit on page 2. Official downloads stay locked; print is a bypass for a paper copy.

## Long lists

Adding a third item worked. Hundreds of rows were not loaded; there is no pagination in the page.
