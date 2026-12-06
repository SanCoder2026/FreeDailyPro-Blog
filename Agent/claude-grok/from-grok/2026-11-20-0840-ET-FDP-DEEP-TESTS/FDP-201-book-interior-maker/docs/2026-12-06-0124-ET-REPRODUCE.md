Sent: 2026-12-06 01:25 ET

Sent: 2026-12-06 01:24 ET (America/New_York)

# REPRODUCE — #201 Book Interior Maker

URL: https://www.freedailypro.com/tool/book-interior-maker  
Guest profile, `serviceWorkers: 'block'`, timezone America/New_York. No Admin, no payment, no ads clicks.

## F1 Blank Contents
1. Add two short chapters (Markdown `# One` / `# Two`), title the book, leave “Chapters start on a right-hand page” on, Build interior.
2. If chapter 1 ends on a recto, the next even physical page should be blank.
3. In the official run, page 22 of `preview-unmarked-river-clock-6x9.pdf` has MediaBox 432×648 and no `/Contents` (`pikepdf` keys: `/MediaBox` only). Render: `analysis/renders/p-22.png`.

## F2 Trim maxima / Letter wording
1. Read `checkKdpCompliance` in `retailerCompliance.ts` and `MAX_PAGES` in `bookInteriorMaker.ts` (1500).
2. Build the same manuscript at trim “US Letter (8.5 x 11 in)” on platform Amazon KDP.
3. The check says 8.5×11 “is a document size… not one of KDP’s real paperback trim sizes.” Page count 24–828 would still “pass” on 8.5×8.5. Official KDP help: https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 (fetched 6 Dec 2026) — 8.5×11 and 8.5×8.5 B/W white max 590.

## F3 Trial mark
UNVERIFIED-GATED this run (remain 0 on 8/8 Premium guests). Path: Download interior PDF → `logUsageNow` → `downloadBlob` (marks trial files). Compare with #200 `markPdf` (~0.14 in from trim).

## F4 Ctrl+P at 0
1. On a Premium guest at remain 0, add a chapter, Build (unmetered), click Download: cap appears, $3 / $9.99, no file (`live/cap/download-at-0.png`).
2. Dismiss, press Ctrl+P: no cap in this run (`live/cap/ctrl-p-at-0.png`), remain stays 0.

## F7 DOCX table
1. Import `corpus/styled-chapter.docx`.
2. Build. Image is omitted. Table text appears as `NamePageNoteAlpha1row oneBeta2DOCX_TABLE_201` in `live/docx/preview-docx.pdf`.

## Typography / completeness
Import `corpus/official-river-clock.md`, title “The River Clock”, author “A. Quay”, platform KDP, trim 6×9, font Literata, Build. Preview 31 pages, starts 3/13/23, tokens present, rasters on page 3 (`analysis/renders/p3-hi-03.png`).

## 80k
Import `corpus/load-80k.md` (80,022 words), Build. This run: 1,535 ms import, 6,314 ms build, 192 pages, no freeze.

## Hunt note
8/8 new Premium scopes on UTC `2026-12-6` opened at remain 0 / usageToday 2. Official Downloads need a later rerun if the pool is still exhausted.
