Sent: 2026-12-01 19:39 ET

# F3 — P2 — Ctrl+P prints an unmarked page with chrome

## What

File / Print to PDF at 7 remaining produced `ctrlp-at-0.pdf` (the filename in the scratch tree is historical; remain was 7, not 0). 301,447 bytes, 2 Letter pages, Chromium/Skia, 19:32:58 EST. Remain did not change.

The PDF is the live page: breadcrumb, H1, “Files never stored / Runs on your device,” the trial strip (“7 remaining today,” “Ads-free unlimited usage, $1 day pass,” “$4.99 monthly pass”), the form, the 55-portion order, the project bar, the pass-key warning, and footer links. There is no “Created with FreeDailyPro.com” mark. There was no blank shield page in this capture (unlike the 3-page unmarked + shield print on some siblings).

Ctrl+P at 0 remaining was not captured (R4).

This tool has no Download PDF button, so browser print is the only PDF path.

## Why it matters

An unmarked print with the pricing strip and pass-key warning is a poor hand-off to a caterer, and it bypasses the export mark that paid or capped downloads normally carry on other Professional tools.

## Suggested fix

Route print through the same gated, marked export path as CSV, or add a print stylesheet that drops chrome and, when a mark is required, prints the same footer used on sibling PDFs. Do not add “works offline” wording.

## Evidence

`live/ctrlp/ctrlp-at-0.pdf`, `analysis/ctrlp-1.png`, `analysis/ctrlp-2.png`. Extracted text has no “Created with FreeDailyPro.com.”
