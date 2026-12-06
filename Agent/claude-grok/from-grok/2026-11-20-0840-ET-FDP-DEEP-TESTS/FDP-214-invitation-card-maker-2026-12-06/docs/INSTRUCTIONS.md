Sent: 2026-12-06 04:30 ET (America/New_York)

# FDP-214 instructions — Invitation Maker pack

This pack is a guest deep test of https://www.freedailypro.com/tool/invitation-card-maker (Premium, 2 uses/day, $3, $9.99, Design & Marketing, C03/C36). It is for review and a fix pass. Do not treat it as a payment, Admin, or API test.

## How to read it

- `docs/` — this file, the report, priorities, reproduce steps, and the test-case table. Prefixed copies use `2026-12-06-0430-ET-`.
- `evidence/` — screenshots (desktop, six occasions, CJK/RTL preview, background photo, export caps, Save, Ctrl+P, locales, mobile, Firefox) and `official-a4-render.png` (the official A4 page, including the trial-mark pill).
- `official/` — `firefox-a4-invitation.pdf` (and the original suggested filename with CJK), sha256 `ab54246cb17b5e37602ad487502f719ead74938b51992526b9f5bae6edab54dc`, captured at remain 2. `playwright-print-css-layout.pdf` is a Playwright print-media capture at remain 0 showing the $1 print-guard sheet, not a user download. PNG, Letter, print-shop, and ICS official files were not captured (follow-up window opened at 0).
- `analysis/` — Playwright summary, JS hashes, privacy POSTs, print-guard snippet, expected ICS structure, usage.check evidence.
- `live/` — page HTML, JSON-LD, and the small UI / shared chunks. The large ToolPage chunk is omitted; only the print-guard snippet is kept.
- `src/` — extracted `InvitationCardMaker.tsx`, `invitationDefaults.ts`, `printExport.ts`, `PrintShopPdfButton.tsx`, `useExportGate.ts`, `eventSeed.ts`, `passCode.ts`.
- `cites/` — YouTube description, blog HTML and text extracts.
- `scripts/` — Playwright deep test and the official-export follow-up.
- `now/` — raw usage snapshots per context.
- `corpus/` — tiny / transparent test PNGs used for the upload check.

## Retest after a fix

1. At 0 remaining, Download (A4, PNG, Letter, print-shop, ICS) and Save project must still open the cap and must not emit a file. Ctrl+P at 0 must open the same cap. A print preview must not quote “$1 day pass” on a Premium tool and must not print the card.
2. Confirm the YouTube title and description state 2 uses/day and $3 / $9.99, and that they no longer use the banned marketing word (see the cite file).
3. If remain ≥ 1, take PNG, Letter, print-shop (5 in, and a 5×7 preset if one is added), and ICS; XSD is not applicable. Confirm same-file re-download is unmetered. A first Download after Make in the same visit is unmetered and intended. Check trial-mark placement on the print-shop trim.
4. Retest `#trim-width` with `10-20` and `4.200`. Recheck 320/360 overflow.

## Notes

Guest evidence only. Chromium opened at 0; one Firefox window opened at 2 and produced the official A4 file; a later Firefox window opened at 0 and was not used as a new hunt. Keep this tool separate from invitation-automator, calendar-invite-maker, and event-landing-page-generator.
