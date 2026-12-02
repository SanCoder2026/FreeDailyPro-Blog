Sent: 2026-12-01 20:06 ET

# F4 — P2 outputs, Unicode, Ctrl+P and charging

**Result:** reproduced.

## Official default exports (Fill rows, 20 × 3 × 3 m, 30 × 20 m hall)

Independent checks all agree with the entered values.

- CSV (480 B, UTF-8 BOM, CRLF): columns Label, Type, X (m), Y (m), Width (m), Depth (m), Area, Note. Booths 1–9 at y=1, x=1,4,…,25; 10–18 at y=7; 19–20 at y=13; each 3 × 3, area 9. Byte-level match to the Fill rows formula. `csvParse` formula-escapes cells that start with `= + - @`.
- PDF (2,861 B, pdf-lib, 1 page, Letter landscape 792 × 612 pt): title “Exhibition hall”, “30 x 20 m - 20 booths”, “Grid lines every 2 m”, footer mark “Created with FreeDailyPro.com”. Hall rectangle 43.5 × 72, size 705 × 470 pt (scale 23.5 pt/m). Twenty booth rectangles 70.5 × 70.5 pt (3 m). Fonts: Helvetica / Helvetica-Bold, WinAnsi. No on-page “Prepared” date. Info dictionary `CreationDate` is `D:20261202005954Z` (00:59:54 UTC = 19:59:54 EST on 1 December).
- PNG (101,160 B, 1600 × 1163, no DPI tag): hall starts under a 1.8-unit title band; booth 1 occupies the 3 × 3 m cell; aisle gaps are white. Title “Exhibition hall” and the trial mark are in the pixels. Vertical scale is 0.028% off because SVG height is `round(21.8 × 1600/30)` = 1163 (not a metre error).

Each official file cost one use (10→9 PDF, 9→8 PNG, 8→7 CSV). Fill rows was uncharged.

## Unicode / formula edge (30 back-to-back booths)

Title `東京会場 🚀 القاعة`, booth 1 note `=1+2 <script>alert(1)</script> 東京屋 مورد 🎉`.

- CSV (761 B): note stored as `'=1+2 <script>… 東京屋 مورد 🎉` (leading apostrophe, Unicode kept).
- PNG (128,904 B): title band shows the CJK, emoji and Arabic correctly, plus the trial mark.
- PDF (168,917 B): the title span is missing; the exhibitor line is `1: =1+2 <script>alert(1)</script> ` with CJK / Arabic / emoji dropped. Helvetica WinAnsi is what is drawn. A DejaVu CID font is present in the file but not used for those spans.

## Charging

- Rapid same-file CSV: 12 clicks, about 180–230 ms apart, **1 charge** (10→9 on click 1; clicks 2–12 stayed at 9). Same skip class as #185 / #191 / #192.
- Unique PNG (title changed each time): each click charged, 9→0.
- There is no Copy button (N-A for the Copy-at-N/1/0 carry-over).
- Cap at 0, after Fill rows: title “Today’s trial uses are done.” Body: today’s 10 trial uses are shared by all Professional Tools; Monthly $4.99 or Day Pass $1; “Either pass removes the “Created with FreeDailyPro.com” mark from your PDFs and images.” Not now / Close. Toast: downloading was not done; uses start again at midnight UTC. Workflow products are not included. The generic PDF/image mark sentence applies to this tool’s PDF and PNG; a CSV click at 0 is also blocked (toast only once the dialog was dismissed).

## Ctrl+P at 0

CDP Letter print, 3 pages, Chromium/Skia, 20:04:02 EST. Page chrome (breadcrumb, Quick Buy, “Ads-free unlimited usage”, 0 remaining, cap toast, tool URL). The booth grid is on page 2. **No** “Created with FreeDailyPro.com” trial mark. Page 3 is the About / Guides footer, not a blank shield (brightness ~214, with text). This is an unmarked print of the plan with page chrome.
