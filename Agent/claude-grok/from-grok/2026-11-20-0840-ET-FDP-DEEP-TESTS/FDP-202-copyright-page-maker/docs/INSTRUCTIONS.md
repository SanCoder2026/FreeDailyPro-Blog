Sent: 2026-12-06 01:50 ET

Sent: 2026-12-06 01:48 ET (America/New_York)

# INSTRUCTIONS — #202 Copyright Page Maker (rebuilt)

Claude should treat this as a legal-text / imprint generator, not a full interior typesetter. Keep it beside #201 and the Book Writing Toolbox. Shared `BOOK_SIZES` / Literata must stay in step with #201 when trim or fonts change.

This pack was rebuilt after a box loss. Hashes differ from the lost first zip; F1/F2/F4/F5/F6/F7 are the same; F3 and unique / same-file Download are now live-verified.

## Must fix
1. **ISBN-13 prefix (F1).** In `isbnStatus` / `validateCopyright`, a 13-digit value that does not start with 978 or 979 should be an error (or a very clear warning that it is not an ISBN). Reuse `analyzeIsbn` from `isbnChecker.ts` if possible. Re-test with `5012345678900` (must not “pass”) and with `978-0-306-40615-7` and a valid 979 number (must still pass the digit check, without claiming the number was issued).
2. **Failed check digit blocks export (F2).** Re-test `978-0-306-40615-8` and the typo set in the ISBN field: Download and Copy disabled, no print-ready file with that ISBN.
3. **Trial badge (F3).** Move `Created with FreeDailyPro.com` so that every edge of the badge is at least 0.25 in from the trim, and not in the verso gutter. Re-measure on a trial Download of a 6×9 page. Do not take payment; if a paid file is later available, confirm it is unmarked.
4. **Print at 0 (F4).** Ctrl+P must open the same cap dialog as Download.

## Should fix
5. Blog 2/day and $3 / $9.99; persist year ranges in the book project (F6).
6. tools.csv / sitemap EPUB output (F7).
7. `/ar` 404, English H1, 320/360 overflow (F5).

## Already verified (do not regress)
Unique Download charges once if it is the first metered action of the visit (2→1 on this run). Same-file re-download does not charge and returns identical bytes. Preview and Save book project are unmetered. Do not treat a same-visit Download after another metered action as a defect.

## Do not
Do not merge this tool into #201 or into Book Writing Toolbox. Do not treat the Toolbox preview watermark as a defect. Do not put no-cost or no-network claims in suggested copy. Do not put the owner’s name in files. Do not present legal points as advice — keep them as owner questions.
