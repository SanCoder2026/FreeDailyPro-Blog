Sent: 2026-12-06 04:20 ET (America/New_York)

# FDP-213 test cases — ONIX Metadata Generator

Reusable cases for a fix pass. IDs are stable.

| ID | Input / setup | Steps | Expected |
|---|---|---|---|
| TC-01 | Fresh guest, desktop | Open `/tool/onix-generator` | 200, H1 “ONIX Metadata Generator”, trial strip 2 uses/day, $3 / $9.99 visible |
| TC-02 | Harbor Falls record | Title, ISBN 978-1-4028-9462-6, publisher, date 2026-03-15, contributor, pages 320, BISAC FIC027020, price 14.99 USD | Preview is `ONIXMessage release="3.0"` reference XML; Header/Sender/SentDateTime, RecordReference, NotificationType 03, ProductID 15 and 03, DescriptiveDetail, PublishingDetail, ProductSupply present; XSD 3.0.8 + Issue 75 = 0 errors; no trial mark in the XML |
| TC-03 | ISBN `5012345678900` | Type into ISBN-13 | Rejected (not 978/979). No XML |
| TC-04 | ISBN `9790123456785` | Valid form + this ISBN | Must be rejected as ISBN-13 / type 15 (979-0 is ISMN). Today this **fails** |
| TC-05 | ISBN `9781402894620` | Type into ISBN-13 | “last digit should be 6” |
| TC-06 | ISBN-10 `0-306-40615-2` | Type into ISBN-13 | Rejected with convert offer `9780306406157` |
| TC-07 | Title `你好 & <Guide> 😀` | Valid form otherwise | TitleText is `你好 &amp; &lt;Guide&gt; 😀`; UTF-8; XSD-valid |
| TC-08 | Two contributors, two prices (USD 14.99 type 01 and GBP 9.99 type 01) | Add contributor / Add price | Both appear; XSD-valid. Duplicate currency+type refused |
| TC-09 | Prices `4.200`, `1e9`, `10-20`, `49,99`, `-1`, `0`, `7.5`, `14.99` | Native-set the amount (type=number may block `fill()`) | First six block XML; `7.5` and `14.99` accepted |
| TC-10 | Dates `2026-03-15`, `2026-03`, `2026`, `2025-02-29`, `1e9` | Publication date | 20260315 format 00; 202603 format 01; 2026 format 05; 29 Feb 2025 and `1e9` rejected |
| TC-11 | Remain 0, Download .xml | Click Download | Cap, $3 / $9.99, no file, no usage.log |
| TC-12 | Remain 0, Copy XML | Click Copy XML | Cap, $3 / $9.99 |
| TC-13 | Remain 0, Ctrl+P | Print | Cap dialog (today: missing) and print-guard must quote $3 (today: $1) |
| TC-14 | Remain ≥ 1, Download then re-download | Same visit, same bytes | First Download may take one use; same-file re-download must not; Download after a use already taken in the visit is unmetered |
| TC-15 | Privacy | Fill the form, watch POST bodies | No title / ISBN / contributor in network POSTs |
| TC-16 | Locales `/es`, `/fr` | Open locale URLs | 200, `html lang` set; after a localization pass, H1 and body should not stay English-only |
| TC-17 | Mobile 320 / 360 / 390 | Open and screenshot | No meaningful overflow; 390 already clean |
| TC-18 | axe wcag2a/aa | Desktop and 390 | Green success text meets contrast |
| TC-19 | ProductForm EA | Select ebook (EA) | XML has ProductForm EA and EPUB detail E101 if that path is still offered; required for Google Play ingest (BC will not create a Play entry) |
| TC-20 | YouTube | Description of `ihQfbYIUolw` | 2 uses/day and the $3 / $9.99 prices; ideally embedded or linked on the page |

Scripts: `scripts/px213.js` (guest Playwright), `scripts/analyze-offline.mjs` (engine + XSD). Schema files: `xsd/xsd3.0/`.
