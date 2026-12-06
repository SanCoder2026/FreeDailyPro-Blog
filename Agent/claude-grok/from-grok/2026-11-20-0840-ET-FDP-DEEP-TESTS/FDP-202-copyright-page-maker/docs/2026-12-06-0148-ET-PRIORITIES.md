Sent: 2026-12-06 01:50 ET

Sent: 2026-12-06 01:48 ET (America/New_York)

# PRIORITIES — #202 Copyright Page Maker (rebuilt)

Hashes in this pack differ from the lost first zip. Findings F1, F2, F4, F5, F6 and F7 are unchanged. F3 is now live-verified.

## P0
None. Form text did not appear in captured app POSTs.

## P1
1. **F1 — Require a 978 or 979 prefix on ISBN-13.** “Check digit passes.” must not be shown for a 13-digit EAN such as `5012345678900`, and that value must not be printed as `Paperback ISBN:` without a clear warning. Reuse the wording already in `isbnChecker.ts`. Evidence: `preview-unmarked-non978-ean-6x9.pdf`.
2. **F2 — Failed check digits should block export.** Keep the typo warning, but disable Download / Copy (or raise an error) while any filled ISBN is `isbnStatus === "bad"`. Evidence: UI `disabled=false` on `978-0-306-40615-8`; typo `7.5` printed in `preview-unmarked-isbn-typo-7.5-6x9.pdf`.
3. **F3 — Move the trial badge out of the 0.25 in unsafe zone and off the verso gutter.** Measured on `trial-download-river-clock-6x9.pdf`: 0.226 in from the right trim, 0.193 in from the bottom. Confirm a paid file is clean (no payment in this test).

## P2
4. **F4 — Cap Ctrl+P at 0** with the same $3 / $9.99 dialog as Download and Copy.
5. **F5 — Locales and mobile.** `/ar` 404; English H1 on other locales; overflow at 320/360.
6. **F6 — Blog should state the 2/day Premium pool and $3 / $9.99.** Also persist year ranges in the book project JSON.
7. **F7 — Remove EPUB from this tool’s listed outputs**, or add a real EPUB export. The Toolbox CTA can stay.
