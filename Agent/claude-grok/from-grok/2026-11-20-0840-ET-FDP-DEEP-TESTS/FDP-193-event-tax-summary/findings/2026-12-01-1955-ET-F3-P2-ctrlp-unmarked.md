Sent: 2026-12-01 19:56 ET

# F3 — P2 — Ctrl+P at 0 prints an unmarked page with chrome

## What

File / Print to PDF at 0 remaining produced `ctrlp-current.pdf` (277,053 B, 19:50:59 EST). 2 Letter pages, Chromium/Skia. Remain did not change.

The PDF is the live Sample offsite page: breadcrumb, H1, Premium / Event Suite strip, “0 remaining today,” the cap banner, the “not tax advice” notice, the $0.00 / $161.70 / −$161.70 cards, the tables, the project bar and the pass-key warning. There is no “Created with FreeDailyPro.com” mark. There was no near-blank shield page in this capture (unlike some recent Event tools).

Official Download PDF is marked and is the right hand-off, but at 0 it is blocked, so browser print is the only PDF path a capped guest still has.

## Why it matters

An unmarked print with the pricing strip and pass-key warning is a poor hand-off of a sheet meant for an accountant, and it bypasses the export mark.

## Suggested fix

Route print through the same gated, marked export path as Download PDF, or add a print stylesheet that drops chrome and, when a mark is required, uses the same footer as the official PDF. Do not add “works offline” wording.

## Evidence

`live/ctrlp/ctrlp-current.pdf`, `analysis/ctrlp-1.png`, `analysis/ctrlp-2.png`.
