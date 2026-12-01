Sent: 2026-12-01 15:43 ET

# F3 — Official outputs, trial mark, CJK/Arabic, Ctrl+P (P2)

Official files from the 15:19–15:20 ET capture (`live/charge/`), guest uses spent as recorded in REPORT.md.

- `seating-plan.pdf` — portrait Letter, 146,299 bytes, 1 page, pdf-lib, **empty Title metadata**. Subtitle "12 guests seated at 2 tables." CJK and Arabic are visible as images; the text layer has empty bullets in their place. Formula name is printed raw. Mark: "Created with FreeDailyPro.com" pill, bottom-right, y≈762. No page numbers. The pill does not cover table names or the last row.
- `find-your-table.pdf` — A–Z list plus an Other section that **visually** lists مريم حسن and 東京 花子 at Table 1; the text layer shows blank names under Other. Mark same position; does not cover the list.
- `table-cards.pdf` — 12 cards on 2 Letter sheets (layouts cap 2000 guests). Page 2 visually shows مريم حسن and 東京 花子 with QR codes. All 12 QR codes decoded to `https://www.freedailypro.com/find-your-table.html#t=...&n=...&e=...` (hash only, including CJK/Arabic/formula). Mark on both pages, does not cover card names.
- `seating-plan.csv` — 486 bytes, UTF-8 BOM, columns Table, Guest, Organisation, Seats, Dietary, Access. CJK/Arabic as text. Formula escaped as `'=HYPERLINK("http://evil.example","x")`. Seats are heads. Declined omitted. Numbers in Seats are plain integers.
- Copy — 199 characters, tables and names as text (CJK/Arabic kept). Formula name **unescaped**. If this is pasted into a spreadsheet, that is formula injection; the CSV path is already guarded.

Ctrl+P (`live/dom/ctrlp-page.pdf`, Chromium print, 3 Letter pages) prints the live form, tiles, assignments and CJK/Arabic as text, **without** the trial mark, and does not spend a use. That is a mark (and metering) bypass of the official download, same class as recent Event tools. It is the form, not a clean plan layout.

#172's "mark covers the page number" is **not reproduced** here: these official files have no page numbers, and the pill sits in empty bottom-right space.
