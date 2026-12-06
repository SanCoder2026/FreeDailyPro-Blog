Sent: 2026-12-06 03:59 ET

Sent: 2026-12-06 03:58 ET (America/New_York)

# FDP-210 Print Cost and Royalty Calculator — how to use this pack

This zip is a guest deep test of https://www.freedailypro.com/tool/print-royalty-calculator (Professional, 10 uses/day, $1 Day Pass, $4.99 monthly), run on 6 Dec 2026 in America/New_York.

## What’s in here

- `docs/` — REPORT, PRIORITIES, REPRODUCE, test-cases, and this file (dated copies and short names).
- `evidence/` — screenshots (defaults, large trim, $9.98/$9.99, table trap, typo, copy cap, Save, Ctrl+P, locales, mobile, Firefox).
- `official/` — unmetered on-screen result dumps and `book.book.json` saved at 0 remaining (see `official/OFFICIAL-NOTE.txt`).
- `live/` — page HTML and the small tool JS chunks. The 1.8 MB ToolPage chunk is omitted.
- `src/` — `printRoyalty.ts`, `PrintRoyaltyCalculator.tsx`.
- `cites/` — live KDP G201834340 / G201834330 (and extracts), the dedicated FDP blog, Kindlepreneur fetch.
- `analysis/` — offline engine results, typo log, privacy POSTs, Playwright summary.
- `scripts/` and `now/` — Playwright and usage snapshots.

## How to read it

Start with REPORT.md (verdict, 22-check table, owner questions), then PRIORITIES.md. The two P1s are the 50/60% rate not being applied at candidate prices, and the still-stale 80,000-word blog section from #206.

## Retest notes

- Guest or a fresh profile only. Never Admin, never complete a payment, never click ads.
- Box clock may be UTC; prefix files and Sent lines with `TZ=America/New_York date`.
- If guests open at 0 remaining, record GATED with deviceId and `usage.check`. Cap usage hunts at 5 contexts. If a window organically shows remain ≥ 1, take official output there; do not start a new hunt after closing it.
- Do not treat the page-issued `admin.access` batch item as tester use of an admin API.
