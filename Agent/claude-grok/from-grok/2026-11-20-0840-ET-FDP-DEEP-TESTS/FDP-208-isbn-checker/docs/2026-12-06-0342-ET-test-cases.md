Sent: 2026-12-06 03:43 ET

Sent: 2026-12-06 03:42 ET (America/New_York)

# FDP-208 ISBN Checker and Converter — test cases

Live URL: https://www.freedailypro.com/tool/isbn-checker
Professional, 10/day, $1 / $4.99. Guest only. TZ=America/New_York.
Scripts: `scripts/px208.js`, `scripts/px208-ff-official.js`, `scripts/analyze-offline.mjs`.

| ID | Input | Steps | Expected | Live 6 Dec 2026 |
|---|---|---|---|---|
| TC-01 | `978-0-306-40615-7` | Example or paste | Valid ISBN-13; hyphens unchanged; ISBN-10 `0-306-40615-2`; English language | PASS |
| TC-02 | `978-0-306-40615-8` | Paste | Bad check digit; last digit should be 7 | PASS |
| TC-03 | `080442957X` / `080442957x` | Paste each | Valid ISBN-10; ISBN-13 `978-0-8044-2957-3` | PASS |
| TC-04 | `0-306-40615-2` | Paste | Converts to `978-0-306-40615-7` | PASS |
| TC-05 | `ISBN: 978-0-306-40615-7`; spaces; en/em dashes; `978-030-640-615-7` | Paste each | Valid; hyphens repaired | PASS |
| TC-06 | `5012345678900` | Paste | Not an ISBN (EAN prefix) | PASS |
| TC-07 | 977 ISSN-style 13-digit EAN; 12-digit UPC | Paste | Rejected | PASS |
| TC-08 | `9790123456785` (979-0) | Paste | Not a valid ISBN (ISMN range) | FAIL — Valid ISBN-13 + barcode |
| TC-09 | `9798200000005` (979-8 US) | Paste | Valid ISBN-13, no ISBN-10, hyphen 979-8-200-00000-5 | PASS |
| TC-10 | `9783045000006` | Paste | No hyphen (live 978-3 range unassigned) | FAIL — 978-3-04-500000-6 |
| TC-11 | `9788115000009` | Paste | Hyphen 978-81-15000-00-9 (live length 5) | FAIL — 978-81-15-00000-9 |
| TC-12 | Typo set + `0` | Paste each | Rejected | PASS |
| TC-13 | Fullwidth digits; leading/trailing junk | Paste | Rejected | PASS |
| TC-14 | Bulk 1,000+ lines + `=CMD`, `@SUM`, `-HYPERLINK` | Bulk tab / offline CSV | All processed up to 5,000; formula cells quoted | PASS ( `-1` left unquoted) |
| TC-15 | Copy / SVG / PNG / CSV at remain 0 | Click each | Cap dialog, no file | PASS |
| TC-16 | Save book project at remain 0 | Click Save | File downloads; remain stays 0 | Observed (unmetered). Owner question |
| TC-17 | Ctrl+P at remain 0 | Synthesize print | Cap dialog | FAIL — no dialog |
| TC-18 | One use per visit + same-file re-download | Remain ≥ 1; unique SVG; click again | First click −1 use; same file uncharged | UNVERIFIED-GATED |
| TC-19 | Official barcode + add-on $14.99 | Remain ≥ 1; PNG; zbarimg | 9780306406157 and EAN-5 51499; mark outside quiet zones | Code-replay PASS; official GATED |
| TC-20 | Quick Buy | Click | Email modal; no card | PASS (stopped) |
| TC-21 | Mobile 320 / 360 / 390 | Open, click Example | Still valid; no harmful overflow | PARTIAL (overflow 9 / 17 / 0) |
| TC-22 | Locales es / ar / fr | Open locale URLs | Localized body, or 404 only if not in hreflang | PARTIAL (body English; /ar 404) |
| TC-23 | Blog / FAQ examples | Recompute 978-0-306-40615-7, X, 979 | Match live tool | PASS examples; FAQ range wording stale |
| TC-24 | Privacy | Watch POSTs while pasting ISBNs | No ISBN lookup upload | PASS |
| TC-25 | axe wcag2a/aa | Desktop and 390 | No serious/critical | PASS (clean) |
