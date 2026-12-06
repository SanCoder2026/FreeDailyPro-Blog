Sent: 2026-12-06 04:30 ET (America/New_York)

# FDP-214 priorities — Invitation Maker

## P0

None confirmed.

## P1

1. **Ctrl+P at 0 remaining is not capped**, and the shared ToolPage print-guard quotes **$1**, not this tier’s **$3**. Confirmed with a Playwright print-media PDF whose only extractable text is: “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.” The tool’s own `@media print` CSS reveals `#invite-print-area`; that must not win over the cap. Download and Save project already cap correctly with $3 / $9.99. This is a defect, not an owner question.
2. **YouTube title and description.** `CHqcfo6aFyo` is flagged in tools.csv (`video_title_has_free` = y). The published description talks about daily uses with no account and never states 2 uses/day or $3 / $9.99. Exact wording is in `cites/youtube-CHqcfo6aFyo-description.txt`.

## P2

3. Print-shop **Finished width (in)** accepts typo strings via `parseFloat`: `10-20` becomes 10 and is in range; `4.200` becomes 4.2. Reject or confirm these. `1e9`, `49,99`, and `-1` already fail the 2–24 range; `7.5` is fine.
4. No presets for standard invitation sizes (5×7 in, A6, A5, 4×6) or social/phone sizes. The default card is almost square (~496×474 CSS px). Print-shop default 5 in width therefore prints at about 5×4.78 in, not 5×7. No 2-up / 4-up and no drawn crop marks (print-shop sets TrimBox/BleedBox only).
5. The tool’s own blog (`/blog/invitation-card-maker`) omits the Premium 2 uses/day pool and the $3 / $9.99 prices. The Automate post states 2 uses/day but not the dollar amounts. JSON-LD Offer is $9.99/month only.
6. tools.csv output types are `ICS;PDF`; live also offers PNG, a print-shop PDF, and a batch ZIP.
7. `/es` and `/fr` keep an English H1 and English UI; card date/time stay en-US / 12-hour. (`/ar` 404 is expected — not in hreflang.)
8. Mobile: 16 px overflow at 320 (Add Image Block) and 17 px at 360; 390 clean.
9. No warning for HEIC, very large, or low-resolution uploads. Background photos work as local `data:` URLs (keep that).
10. Personalised QR is not shown on the live preview (`qr` stays null until the ZIP run).
11. Owner question (not a code defect): do six occasion gradients, a matching .ics, a bleed PDF, and a guest-pass ZIP stay on the Premium $3 / $9.99 tier given Canva 5×7 print and Evite-class RSVP hosts? Keep the tool separate from the C03 siblings.

## Do not raise

- Download after Make in the same visit is unmetered and intended.
- ICS at 0 is already capped (via `downloadBlob` / `withDownloadGate`), even though the ICS handler skips `checkExport()`.
- 501-style / `1e9` prices are not applicable; `1e9` on trim width is already out of range.
- Extent of the signed `FDP1` QR (local, no third-party URL) is not a leak.
- Floating local time on the card’s .ics is documented; zoned events belong in Calendar Invite Maker.
