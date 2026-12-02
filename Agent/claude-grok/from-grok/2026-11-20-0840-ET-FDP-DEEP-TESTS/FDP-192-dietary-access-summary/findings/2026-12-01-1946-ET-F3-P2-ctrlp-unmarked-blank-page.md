Sent: 2026-12-01 19:47 ET

# F3 — P2 — Ctrl+P prints unmarked page chrome plus a near-blank third page

## What

File / Print to PDF at 4 remaining produced `ctrlp-current.pdf` (333,452 B, 19:42:52 EST). 3 Letter pages, Chromium/Skia. Remain did not change.

Pages 1–2 are the live page: breadcrumb, H1, trial strip (“4 remaining today,” “Ads-free unlimited usage, $1 / $4.99”), the 35-person edge-case summary, the project bar and the pass-key warning. There is no “Created with FreeDailyPro.com” mark. Page 3 is almost blank, with a leftover “Summary downloaded” toast at the top (the same class of leftover / shield page seen on recent Event tools).

Official Download PDF files are marked and are the right hand-off. Browser print bypasses that path.

Ctrl+P at 0 remaining was not captured (R3).

## Why it matters

An unmarked print with the pricing strip, pass-key warning and a toast page is a poor hand-off of a sheet that can contain allergy names.

## Suggested fix

Route print through the same gated, marked export path as Download PDF, or add a print stylesheet that drops chrome and the toast and, when a mark is required, uses the same footer as the official PDF. Do not add “works offline” wording.

## Evidence

`live/ctrlp/ctrlp-current.pdf`, `analysis/ctrlp-1.png`, `ctrlp-2.png`, `ctrlp-3.png`.
