Sent: 2026-12-01 16:57 ET

# F4 — P2: official files, the mark, Ctrl+P, Test page

## Official files (real)

All times America/New_York. pdf-lib, empty `/Title`. “Created with FreeDailyPro.com” is a bottom-right pill on the badges PDF.

| File | When | Strip | Notes |
|---|---|---|---|
| `name-badges-5392.pdf` (13,604 B, 1 Letter) | 16:43 | 2→1 | Five confirmed guests only (Sofia / Chen / Daniel omitted). Event name Sample offsite. A unique signed QR on each badge (`FDP1.<tag>.<guestId>.<sig>`). Mark present. Sixth Avery 5392 slot empty, so the mark does not sit on a badge in this file. |
| `guest-list.csv` (1,120 B, UTF-8 BOM) | 16:43 | 1→0 | See F3. One `usage.log` POST, no double count. |

Dietary Copy text at 0 remaining succeeded (260 characters) and matched the on-page food/access counts (names omitted from the food block because “Include names” was off; Amara is on the access line).

Labels PDF, dietary PDF/CSV, guest Excel, blank CSV (when uses remain), badge/label Test pages (when uses remain), and re-download are UNVERIFIED-GATED.

Badge and label **Test page** buttons are locked at 0 (cap dialog, no file) — same helper-without-`{free:true}` pattern as #153 (where the Label Sheet Maker video still said “Test page (free)”).

CJK warning on certificates does not apply here; Name Badge Maker can warn that unusual symbols may fail a build. Official Latin names extracted as text.

## Ctrl+P

Playwright `page.pdf()` of the guest list (3 Letter pages, 16:47 ET) includes the list, site chrome, the trial strip and the pass-key warning, and **no** “Created with FreeDailyPro.com” mark.

Suggested direction: set the PDF title metadata. If the sixth 5392 slot is filled, check the mark does not cover a QR. A dedicated print layout would be clearer if print is a product path. Do not use the word “free” or “works offline” in new copy (the door check already says it “runs on your device”).
