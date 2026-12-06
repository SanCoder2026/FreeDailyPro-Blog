Sent: 2026-12-06 03:33 ET

Sent: 2026-12-06 03:33 ET (America/New_York)

# FDP-207 Book Spine and Cover Size Calculator — how to use this pack

This zip is a guest deep test of https://www.freedailypro.com/tool/book-spine-calculator (Professional, 10 uses/day, $1 Day Pass, $4.99 monthly), run on 6 Dec 2026 in America/New_York.

## What’s in here

- `docs/` — REPORT, PRIORITIES, REPRODUCE, test-cases, and this file (dated copies and short names).
- `evidence/` — screenshots (defaults, 78/79, maxima, Lulu/Ingram, caps, Save, Ctrl+P, locales, mobile, Firefox, payment).
- `official/book.book.json` — unmetered Save at 0 remaining, including exact wrap numbers.
- `live/` — page HTML and the small tool JS chunks. The 1.8 MB ToolPage chunk is omitted on purpose; badge geometry is in `analysis/badge-geometry.json`.
- `src/` — pretty versions of the calculator, `bookSpine`, and `coverTemplate`.
- `cites/` — KDP G201953020 / G201857950 extracts, 79-page quotes, Lulu spine-width help, spine blog HTML.
- `analysis/` — math, platforms, badge geometry, GATED record, typo results.
- `scripts/` and `now/` — Playwright and run logs (`run.json`, `run-followup.json`).

## How to read it

Start with REPORT.md (verdict, 22-check table, owner questions), then PRIORITIES.md. Reproduce steps are in REPRODUCE.md. Do not treat open-at-0 as a double charge.

## Retest notes

- Guest or a fresh profile only. Never Admin, never complete a payment, never click ads.
- Box clock may be UTC; prefix files and Sent lines with `TZ=America/New_York date`.
- If a fresh guest opens at 0 remaining, record GATED (usageToday, deviceId, `usage.check` body) and stop hunting the pool (5 contexts max). Product checks (locales, mobile, typo, math) can continue.
- When remain ≥ 1 is available: official PDF page size and trial-mark distance; one-use-per-visit; same-file re-download uncharged; count `usage.log` on the first PDF (watch for `logUsageNow` plus the ToolPage helper).
- Playwright `fill()` cannot type the typo set into `input[type=number]`; use a native value setter, as the scripts do.
- WebKit was not run on this box (missing library). That is an environment gap, not a product finding.
- Do not edit this zip after it is sent. A correction goes in a new file or a later retest pack.

## Commands

    NODE_PATH=/workspace/deep/tools-env/node_modules TZ=America/New_York node scripts/px207.js
    NODE_PATH=/workspace/deep/tools-env/node_modules TZ=America/New_York node scripts/px207-followup.js
