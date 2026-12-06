Sent: 2026-12-06 04:30 ET (America/New_York)

# FDP-214 test cases — Invitation Maker

Reusable cases for a fix pass. IDs are stable.

| ID | Input / setup | Steps | Expected |
|---|---|---|---|
| TC-01 | Fresh guest, desktop | Open `/tool/invitation-card-maker` | 200, H1 Invitation Maker, strip 2 uses/day, $3 / $9.99 visible, six occasion buttons |
| TC-02 | Each occasion | Click Birthday, Wedding, Baby Shower, Anniversary, Graduation, Corporate Event | Preview gradient and emoji change; Corporate Event uses dark/white text |
| TC-03 | Title `Maya Patel & 你好 🎉 عالم`, long message, date 2026-11-19, time 18:30 | Fill the form | Preview and official A4 show CJK, Arabic, emoji; date “Thursday, November 19, 2026”; time “6:30 PM” (today: en-US only) |
| TC-04 | Background transparent PNG | Drop onto the photo field | Preview uses a local `data:` image; no POST of the file; a dark overlay keeps text readable |
| TC-05 | `#trim-width` typo set | Enter `4.200`, `1e9`, `10-20`, `49,99`, `-1`, `7.5`, `5` | After the fix, typo strings are not silently coerced. Today: `10-20`→10, `4.200`→4.2, others out of range or valid |
| TC-06 | Remain 0, each export | A4, PNG, Letter, print-shop, ICS, Save project | Cap, $3 / $9.99, no file, no usage.log |
| TC-07 | Remain 0, Ctrl+P | Print | Cap dialog (today: missing) and print-guard must quote $3 (today: $1) |
| TC-08 | Remain ≥ 1, A4 PDF | Download PDF (A4) | A4 page, raster card, trial mark outside the card, CJK/RTL intact. A verified file is already in `official/firefox-a4-invitation.pdf` |
| TC-09 | Remain ≥ 1, PNG then PNG again | Same visit, same bytes | First Download may take one use; same-file re-download must not |
| TC-10 | Remain ≥ 1, print-shop 5 in | Download print-shop PDF | Page = trim + 0.125 in bleed; TrimBox and BleedBox set; after a size fix, prefer a real 5×7 option; trial mark must not cover names |
| TC-11 | Remain ≥ 1, ICS | Date 2026-11-19, time 18:30 | `.ics` with floating `DTSTART:20261119T183000`, end +2 h, `TRIGGER:-P1D`, escaped commas/newlines |
| TC-12 | Personalise + QR | Project with guests, Make all invitations | One ZIP, optional `FDP1` QR that decodes to a local pass (no third-party host); preview should show a sample QR |
| TC-13 | Privacy | Fill the card and drop a photo | No title, RSVP, or image bytes in network POSTs |
| TC-14 | Locales `/es`, `/fr` | Open locale URLs | 200, `html lang` set; after a localization pass, H1, UI, and date/time should follow the locale |
| TC-15 | Mobile 320 / 360 / 390 | Open and screenshot | No meaningful overflow; 390 already clean |
| TC-16 | axe wcag2a/aa | Desktop and 390 | 0 violations (already true on this build) |
| TC-17 | YouTube `CHqcfo6aFyo` | Read title and description | 2 uses/day and $3 / $9.99; title and description must not use the banned marketing word |

Scripts: `scripts/px214.js` (guest Playwright), `scripts/px214-official-ff.js` (official-export follow-up). Official A4: `official/firefox-a4-invitation.pdf`.
