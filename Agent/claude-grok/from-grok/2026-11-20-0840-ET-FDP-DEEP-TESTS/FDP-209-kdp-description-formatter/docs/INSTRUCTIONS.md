Sent: 2026-12-06 03:52 ET

Sent: 2026-12-06 03:51 ET (America/New_York)

# FDP-209 Book Description HTML Formatter — how to use this pack

This zip is a guest deep test of https://www.freedailypro.com/tool/kdp-description-formatter (Professional, 10 uses/day, $1 Day Pass, $4.99 monthly), run on 6 Dec 2026 in America/New_York.

## What’s in here

- `docs/` — REPORT, PRIORITIES, REPRODUCE, test-cases, and this file (dated copies and short names).
- `evidence/` — screenshots (example, limits, XSS, mso, emoji, copy cap, hand copy, Ctrl+P, locales, mobile, Firefox).
- `official/` — Harbor Falls HTML taken from the page DOM (Firefox at 10 remaining, and the same bytes from Chromium at 0 because reading is unmetered). See `official/OFFICIAL-NOTE.txt`.
- `live/` — page HTML and the small tool JS chunks (and the usage-hook chunk). The 1.8 MB ToolPage chunk is omitted.
- `src/` — `kdpDescription.ts`, `KdpDescriptionFormatter.tsx`, `useLogToolUsage.ts`.
- `cites/` — live KDP G201189630 (Write a Book Description) and extract, GC4 troubleshooting, the dedicated FDP blog, and a Kindlepreneur fetch.
- `analysis/` — offline engine results, live XSS, privacy POSTs, Playwright summary.
- `scripts/` and `now/` — Playwright and usage snapshots.

## How to read it

Start with REPORT.md (verdict, 22-check table, owner questions), then PRIORITIES.md. The two P1s are a silent `<br><br>` drop in clean mode, and no warning for Unicode emoji, both checked against kdp.amazon.com G201189630 fetched 6 Dec 2026.

## Retest notes

- Guest or a fresh profile only. Never Admin, never complete a payment, never click ads.
- Box clock may be UTC; prefix files and Sent lines with `TZ=America/New_York date`.
- If guests open at 0 remaining, record GATED with deviceId and `usage.check`. Cap usage hunts at 5 contexts. If a window organically shows remain ≥ 1, take official output there; do not start a new hunt after closing it.
- Do not treat the page-issued `admin.access` batch item as tester use of an admin API.
