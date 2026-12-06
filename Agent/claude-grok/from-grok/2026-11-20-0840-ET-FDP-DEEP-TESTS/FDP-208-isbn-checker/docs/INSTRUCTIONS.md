Sent: 2026-12-06 03:43 ET

Sent: 2026-12-06 03:42 ET (America/New_York)

# FDP-208 ISBN Checker and Converter — how to use this pack

This zip is a guest deep test of https://www.freedailypro.com/tool/isbn-checker (Professional, 10 uses/day, $1 Day Pass, $4.99 monthly), run on 6 Dec 2026 in America/New_York.

## What’s in here

- `docs/` — REPORT, PRIORITIES, REPRODUCE, test-cases, and this file (dated copies and short names).
- `evidence/` — screenshots (example, 979-0, stale hyphen, EAN reject, caps, Save, Ctrl+P, locales, mobile, Firefox, payment).
- `official/` — unmetered `book.book.json`, plus **code-replay** barcodes (not site downloads; see `CODE-REPLAY-NOTE.txt`).
- `live/` — page HTML and the small tool JS chunks. The 1.8 MB ToolPage chunk is omitted.
- `src/` — `isbnChecker.ts`, `isbnRanges.generated.ts`, `isbnBarcode.ts`, `IsbnChecker.tsx`, book-project sources.
- `cites/` — live RangeMessage.xml, ISBN blog, IBAN/VIN blog.
- `analysis/` — offline engine results, range diff, hyphen examples, barcode rasters.
- `scripts/` and `now/` — Playwright and run logs.

## How to read it

Start with REPORT.md (verdict, 22-check table, owner questions), then PRIORITIES.md. A passing check digit on a 979-0 number is still a P1 even though a range note is also shown.

## Retest notes

- Guest or a fresh profile only. Never Admin, never complete a payment, never click ads.
- Box clock may be UTC; prefix files and Sent lines with `TZ=America/New_York date`.
- If a fresh guest opens at 0 remaining, record GATED (usageToday, deviceId, `usage.check` body) and stop hunting the pool (5 contexts max). Product checks can continue.
- One Firefox window in this run showed 10 remaining; a follow-up Firefox guest opened at 0. If remain ≥ 1 appears again, take official SVG/PNG immediately, count `usage.log`, re-download the same file, and zbarimg the official PNG (trial mark vs quiet zones).
- Playwright `fill` works on this text field (it is not `type=number`).
- `zbarimg --set ean5.enable=1` is required to read the price add-on.
- WebKit was not run on this box (missing library in prior packs). That is an environment gap, not a product finding.
- Do not edit this zip after it is sent. A correction goes in a new file or a later retest pack.

## Commands

    NODE_PATH=/workspace/deep/tools-env/node_modules TZ=America/New_York node scripts/px208.js
    NODE_PATH=/workspace/deep/tools-env/node_modules TZ=America/New_York node scripts/px208-ff-official.js
    node scripts/analyze-offline.mjs
