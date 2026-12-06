Sent: 2026-12-06 04:12 ET

Sent: 2026-12-06 04:10 ET (America/New_York)

# FDP-212 instructions — User Manual Writer pack

This pack is a guest deep test of https://www.freedailypro.com/tool/user-manual-writer (Premium, 2 uses/day, $3, $9.99, C40). It is for review and a fix pass. Do not treat it as a payment, Admin, or API test.

## How to read it

- `docs/` — this file, the report, priorities, reproduce steps, and the test-case table. Prefixed copies use `2026-12-06-0410-ET-`.
- `evidence/` — screenshots (desktop, TOC, XSS, print cap, Ctrl+P, locales, mobile, Firefox).
- `official/` — `playwright-print-css-layout.pdf` is a Playwright print-media capture at remain 0, showing the $1 print-guard sheet. It is **not** a user Print / Save as PDF download.
- `analysis/` — Playwright summary, typo log, privacy POSTs, JS hashes, print-guard snippet, usage.check evidence.
- `live/` — page HTML, JSON-LD, and the small UI chunk. The 1.8 MB ToolPage chunk is omitted; only the print-guard snippet is kept.
- `src/UserManualWriter.tsx` — extracted source (179 lines).
- `cites/` — YouTube oEmbed and description (“10 trial usages every day.”), plus page text.
- `scripts/` — Playwright deep test.
- `now/` — raw usage snapshots per context.

## Retest after a fix

1. At 0 remaining, Print / Save as PDF must still open the cap and must not print.
2. Ctrl+P at 0 must open the same cap dialog. A print preview must not show the manual, and must not say “$1 day pass” on a Premium tool (it should follow the $3 / $9.99 copy, or not print at all).
3. Confirm the YouTube description (and the 64 s walkthrough, if it is rerecorded) state 2 uses/day and the Premium prices.
4. If remain ≥ 1, use Print / Save as PDF once, then check that a second print in the same visit is unmetered (intended). A later visit must not be charged again for the same unchanged output only if that rule is implemented; do not treat a first Print in a new visit as a bug.
5. Re-run axe on the delete buttons and heading fields. Recheck 320 px overflow.
6. There are still no numeric fields; do not fail typo tests on the Version text box unless a numeric version field is added.

## Notes

Guest evidence only. The five usage hunts all opened at 0 remaining on the Premium pool. This is a plain-text section template plus the browser print dialog, not an AI writer and not a Document360-class manual system. Keep it separate from catalog-maker and magazine-maker.
