Sent: 2026-12-06 04:38 ET

Sent: 2026-12-06 04:37 ET (America/New_York)

# FDP-215 instructions — Meme Generator pack

This pack is a guest deep test of https://www.freedailypro.com/tool/meme-generator (Premium, 2 uses/day, $3, $9.99, Design & Marketing, C15). It is for review and a fix pass. Do not treat it as a payment, Admin, or API test.

## How to read it

- `docs/` — this file, the report, priorities, reproduce steps, and the test-case table. Prefixed copies use `2026-12-06-0437-ET-`.
- `evidence/` — screenshots (desktop, upload, default and CJK/RTL canvas, download cap, Ctrl+P, GIF still, locales, mobile, Firefox, hunts).
- `official/` — `playwright-print-css-layout.pdf` is a Playwright print-media capture at remain 0 showing the $1 print-guard sheet, not a user download. Official `meme.png` was not captured (five hunts at remain 0).
- `analysis/` — Playwright summary, JS hashes, privacy POSTs, print-guard snippet, layout-test results, usage.check evidence.
- `live/` — page HTML, JSON-LD, and `MemeGenerator-dlkrRiTN.js` plus its map. The large ToolPage chunk is omitted; only the print-guard snippet is kept.
- `src/` — extracted `MemeGenerator.tsx` and `memeLayout.ts`.
- `cites/` — YouTube description and blog HTML/text. The YouTube cite keeps the published wording for the copy fix.
- `scripts/` — Playwright deep test and the layout unit test.
- `now/` — raw usage snapshots per context.
- `corpus/` — 800×600, square, transparent, and tiny GIF test files.

## Retest after a fix

1. At 0 remaining, Download Meme must still open the cap and must not emit a file. Ctrl+P at 0 must open the same cap. A print preview must not quote “$1 day pass” on a Premium tool.
2. Confirm the YouTube title and description state 2 uses/day and $3 / $9.99, and that they no longer use the banned marketing word (see the cite file).
3. If remain ≥ 1, take official `meme.png` at the source size, check trial-badge placement, and confirm a same-file re-download in that visit does not take a second use. A first Download after the canvas is already drawn, in a visit that has already taken a use, is unmetered and intended.
4. Recheck 320 overflow and the 390 contrast node. There is still no font-size field unless one is added.

## Notes

Guest evidence only. All five usage hunts opened at 0 remaining on the Premium pool. This is a two-line still captioner; the FAQ is already honest about the limits. Keep it separate from add-text-to-video and caption-generator. Whether it stays Premium is an owner question.
