Sent: 2026-12-01 19:56 ET

# F4 — P2 — Official CSV has no “not tax advice” line

## What

The page notice, the FAQ, Copy text and the official PDF (Note block plus footer) all say “Information only, not tax advice…” The official blog says the disclaimer appears “on screen, and in the PDF footer.”

Official `event-tax-summary.csv` (189 B, UTF-8 BOM, CRLF) has only the data rows and the Collected / Paid / Net totals. There is no disclaimer row. The numbers themselves agree with the page, Copy and PDF (Income No tax 5000 / 0 / 5000; Cost Sales tax 8.25 1960 / 161.7 / 2121.7; Net −161.7). The CSV also omits trailing zeros (161.7 vs $161.70).

This file is the one the blog tells readers to send to an accountant, together with the saved project.

## Why it matters

A spreadsheet that leaves the project can be forwarded without the “not tax advice” wording that every other surface carries.

## Suggested fix

Append the same disclaimer sentence as a final CSV row or a leading comment line, and keep it in Copy and the PDF. Do not use the word “free” in any new visible copy.

## Evidence

`live/charge/csv-sample__event-tax-summary.csv` vs `copy-sample.txt` and `pdf-sample__event-tax-summary.pdf`.
