Sent: 2026-12-01 19:47 ET

# F6 — P2 — Official PDFs use Helvetica WinAnsi and drop CJK / Arabic / emoji; no visible date

## What

Official sample PDFs are clean one-page Letter files from pdf-lib, with a “Created with FreeDailyPro.com” mark. Fonts are Helvetica / Helvetica-Bold, WinAnsi, not embedded as Unicode.

The official edge-case PDF (135,641 B, 19:42:51 EST, still only Helvetica WinAnsi in `pdffonts`) drops:

- Other-note lines “素食: 1” and “حلال: 1” (blank “: 1” rows).
- The access-list name “李娜 — فاطمة 🎉,” leaving a bare “wheelchair” line.

The same names and notes are intact in the official edge CSV and on the live page. The on-page food sheet also keeps them.

The official blog says planners should remember “the date on the PDF matters.” Extracted text and the rendered sample PDF show no visible date. Only pdf-lib CreationDate / ModDate metadata is present (19:42:42 EST on the sample file).

## Why it matters

A kitchen sheet for a guest with a CJK or Arabic name, or a note written in those scripts, can go out with a blank name next to a wheelchair or allergy line. The blog’s “date on the PDF” advice cannot be followed from the face of the file.

## Suggested fix

Use a Unicode-capable font in `packetPages` for this sheet (and other Event PDFs that already hit the same Helvetica limit). Print a short generated date/time on the first page, in the user’s timezone, if the blog’s advice is to stay. Do not add “works offline” wording.

## Evidence

`analysis/pdf-nonames-1.png`, `analysis/pdf-edge-1.png`, `pdffonts` on both official PDFs, `csv-edge__dietary-and-access.csv` (Unicode preserved).
