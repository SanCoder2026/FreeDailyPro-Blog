Sent: 2026-12-06 03:43 ET

Sent: 2026-12-06 03:42 ET (America/New_York)

# FDP-208 ISBN Checker and Converter — `isbn-checker`

Live URL: https://www.freedailypro.com/tool/isbn-checker
Category: Publishing & Print Makers, C39. Professional tool, 10 trial uses/day, $1 Day Pass, $4.99 monthly.
Test window: 6 Dec 2026, about 03:34–03:41 ET (America/New_York). Box clock is UTC; prefixes use TZ=America/New_York.
Guest only. No Admin, no payment completion, no API/MCP, no ad clicks. Owner name is not in this pack.

## What it is

A live ISBN-10 / ISBN-13 validator (no Check button — reading on the page is unmetered). It checks the ISO 2108 check digit, converts 10↔13, hyphenates from the International ISBN Agency RangeMessage, and draws an EAN-13 barcode (optional 5-digit price add-on) that can be downloaded as SVG or PNG. A Bulk tab accepts a list (limit 5,000) and can download a CSV. A shared book-project bar reads and saves the ISBN-13.

Engine: `isbnChecker.ts` (sha256 `deba4660b038907c8b7fdf6a0eaaeb9416e6620aad1d25610ae41ddaa8d1c099`), text-identical to the helper mapped in #202. Hyphen table `isbnRanges.generated.ts` (sha256 `95b5eb795b4c6129316c0f4ed8c6173df195bfd47600cf4c2fc77afc62a3e240`), version **2026-10-30**, 287 registration groups. UI: `IsbnChecker-CbwAln2l.js` (sha256 `c03abaf3ac7c8e369e8d419122d27d557d131dc4b4acd0fce3652699f8201300`). Barcode: `isbnBarcode.ts`.

#202 found that this helper already rejects non-978/979 13-digit EANs, but the copyright-page form did not call it. This standalone tool **does** call `analyzeIsbn`. Live: `5012345678900` is not marked valid; the status is “An ISBN-13 starts with 978 or 979. This number does not, so it is not an ISBN (it may be another EAN barcode).” That #202 gap is not present here.

## Verdict

A capable on-device validator with correct ISBN-10 (including lowercase `x` → X), ISBN-13, 978↔10 conversion, typo rejection, and a scannable EAN-13 + EAN-5 add-on (code-replay). Two P1 issues can still call a non-ISBN or a wrongly hyphenated number “Valid”: (1) a 979-0 ISMN-range code with a passing checksum (`9790123456785`) is shown as **Valid ISBN-13**, with a downloadable “ISBN” barcode; (2) hyphenation uses RangeMessage **2026-10-30**, and the live agency file fetched 6 Dec 2026 differs in **11 groups**, including a German 978-3 range the tool hyphenates that the live file marks unassigned, and an Indian 978-81 range with the wrong registrant length.

No confirmed P0. Most fresh Chromium guests opened at 0 remaining. Copy, SVG, PNG and CSV at 0 open the cap dialog. Save book project is unmetered at 0. Ctrl+P is not capped. Official site downloads were not obtained (a Firefox window briefly showed 10 remaining; a follow-up Firefox guest opened at 0). One-use-per-visit remains UNVERIFIED-GATED.

## GATED trial pool

| Context | deviceId | remain UI | usageToday | allowed | evidence |
|---|---|---:|---:|---|---|
| desktop-1 Chromium | `a421cd0f-2e1e-4881-bda9-5262d54e5d56` | 0 | 10 | false | strip “0 remaining today”; `usage.check` 200 `{"allowed":false,"usageToday":10,"limit":10,"isPro":false,"isAdmin":false,"tier":"professional"}` (batched with `auth.me` and `admin.access`; the test did not call an admin API) |
| locales / mobile Chromium | new ids | 0 | 10 | false | all usage-bearing Chromium contexts opened at 0 |
| Firefox product check | `2114543d-5230-4df1-8fa1-efde8f7f39c7` | 10 | 0 | true | strip “10 remaining today”; screenshot `evidence/browser-firefox.png`. No download was taken in that window (noticed after close). |
| Firefox follow-up | `b03c5080-112c-402d-b651-9f250ef770e0` | 0 | 10 | false | opened about one minute later; no official file |

UTC usage day `2026-12-6`. Official SVG/PNG/CSV from the site: **UNVERIFIED-GATED**. One-use-per-visit and same-file re-download: **UNVERIFIED-GATED**.

## Validator results (live UI + independent recompute)

| Input | Expected | Live |
|---|---|---|
| `978-0-306-40615-7` (example) | Valid ISBN-13; hyphen 978-0-306-40615-7; ISBN-10 0-306-40615-2; group English language | MATCH (Chromium and Firefox) |
| `978-0-306-40615-8` | Bad check digit, should be 7 | MATCH |
| `080442957X` and `080442957x` | Valid ISBN-10; ISBN-13 978-0-8044-2957-3 | MATCH (lowercase x accepted) |
| `ISBN: 978-0-306-40615-7`, spaces, en/em dashes, wrong hyphen placement with the same digits | Valid; re-hyphenated correctly | MATCH |
| `0-306-40615-2` | Converts to 978-0-306-40615-7 | MATCH |
| `5012345678900` (valid EAN, not ISBN) | Not valid ISBN | MATCH — rejected on 978/979 prefix |
| ISSN-style `977…` 13-digit EAN | Not valid ISBN | MATCH |
| 12-digit UPC | Length error | MATCH |
| `9790123456785` (979-0 ISMN range, valid checksum) | Should not be “Valid ISBN-13” | **FAIL** — Valid ISBN-13, hyphens “not done”, “979 numbers have no ISBN-10”, range-not-assigned note, barcode still offered |
| `9798200000005` (979-8 US, assigned band) | Valid ISBN-13, no ISBN-10, hyphen 979-8-200-00000-5, group United States | MATCH |
| `979-10` / `979-11` / `979-13` constructed assigned numbers | Valid, hyphenated, no ISBN-10 | MATCH in the engine (offline) |
| Fullwidth digits `９７８…` | Rejected (no NFKC fold) | MATCH (unexpected character) |
| Leading/trailing junk (`foo …`, `… bar`) | Rejected | MATCH |
| Typo set `4.200`, `1e9`, `10-20`, `49,99`, `-1`, `7.5`, `0` | Rejected | MATCH |

979 numbers correctly refuse conversion to ISBN-10. 978 conversion both ways matches the blog examples (`080442957X` → `9780804429573`).

## P1 — 979-0 shown as a valid ISBN

979-0 is the ISMN (music) prefix, not an ISBN registration group. It is absent from both the tool’s table and the live RangeMessage (groups are 979-8, 979-10, 979-11, 979-12, 979-13 plus the EAN prefix 979). A well-formed 979-0 number with a passing EAN check is still `valid: true`. The UI says **Valid ISBN-13**, offers Copy and a barcode download, and only a smaller “range not assigned / may not be a real ISBN” note. A false “valid” on a non-ISBN code is P1, as specified. Evidence: `evidence/ismn-9790.png`.

## P1 — hyphenation table is behind the live RangeMessage

Live International ISBN Agency RangeMessage was fetched 6 Dec 2026 from https://www.isbn-international.org/export_rangemessage.xml (`MessageDate` “Sun, 6 Dec 2026 08:34:26 UTC”, serial `c4883159-81ac-4cd0-9be2-ba4119e68ea2`). Group count matches (287). **11 groups have different rules:** 978-1, 978-3, 978-625, 978-81, 978-968, 978-970, 978-9910, 978-9915, 978-9917, 978-9924, 978-99997. Details in `analysis/range-diff.json`.

Worked examples:

- `9783045000006` — tool hyphenates **978-3-04-500000-6** (German language, registrant length 2). Live 978-3 rule `0450000-0499999` is **unassigned** (length 0). The tool should not hyphenate. Evidence: `evidence/stale-978-3-hyphen.png`.
- `9788115000009` — tool **978-81-15-00000-9** (registrant length 2). Live 978-81 rule `1500000-1599999` is length **5**, i.e. **978-81-15000-00-9**.
- `9781064325001` — live would hyphenate a new 978-1 block `0643250-0643749` length 7; the tool leaves it unassigned (no hyphen).

The on-page line “Hyphenation uses the International ISBN Agency ranges dated 2026-10-30” is honest about the date, but the FAQ still says the tool “includes the English groups and several large groups,” which understates the 287-group table and does not warn that 11 groups have moved since 30 Oct 2026.

## Barcode, bulk, typo, privacy

EAN-13 quiet zones in `isbnBarcode.ts` are 11 modules left and 7 right (standard). With a $14.99 US add-on the digits are `51499`. SVG rendered from the live source, rasterized, and scanned with zbarimg: `EAN-13:9780306406157`. With `ean5.enable=1`, also `EAN-5:51499`. These are **code-replay** files (`official/CODE-REPLAY-NOTE.txt`), not site downloads. The site PNG goes through ToolPage `downloadBlob`, which may apply the trial mark; whether that mark breaks a scan or the quiet zone is UNVERIFIED-GATED.

Bulk: 1,009 lines parsed (limit 5,000). CSV formula escaping quotes `=`, `+`, `@`, and `-HYPERLINK`. `-1` is left unquoted (Excel treats it as a number). Live Bulk tab counted a 26-line list including the 979-0 ISMN as valid (23 valid / 1 bad check / 2 invalid). CSV download at 0 remaining opened the cap dialog.

No ISBN lookup call was observed. First-party POSTs were `funnel.hit` and `insight.hit`. The ISBN digits were not in those bodies. Third-party: Google Analytics, ads, Funding Choices. Badge: “Files never stored / Runs on your device.” The product copy does not claim the tool runs without a network connection.

## Charging, save, print, payment

- Checking is live and unmetered (intended: reading is unmetered).
- At remain 0, Copy result, SVG, PNG and Download CSV all open the Professional cap dialog (10 uses, $4.99 monthly, $1 Day Pass). PASS.
- Save book project at 0 downloaded `official/book.book.json` (426 bytes, sha256 `4ea6cafe58b44caa1794b29d4d3c8068674ae0cab95a0d9c480a177e201b1bb7`) with `isbn13: 9780306406157`, no cap, remain stayed 0. Same unmetered-Save pattern as #206/#207.
- No Print button. Ctrl+P / `beforeprint` did not open the cap dialog.
- One-use-per-visit and same-file re-download UNVERIFIED-GATED. Code: Copy uses GatedCopy; SVG/PNG/CSV call `logUsageNow()` then `downloadBlob` (possible extra log, unverified).
- Payment: strip shows 10 uses/day, $1 day pass, $4.99 monthly. Quick Buy opens the Day Pass email modal. Stopped. No card. JSON-LD Offer is $4.99 / month only.

## Privacy, mobile, SEO, locales, a11y, YouTube, blog

Mobile: 320 overflow 9 px, 360 overflow 17 px, 390 overflow 0; example still valid. axe wcag2a/aa: desktop and 390 **clean**. `/es` and `/fr` set `lang` but H1/body stay English. `/ar` 404, not in hreflang. Canonical correct. SoftwareApplication + FAQPage (5 questions) + Offer $4.99. No VideoObject. YouTube: channel footer only; tools.csv `has_video` is empty/n. Check 10 FAIL, 12 N/A.

The dedicated post `/blog/validate-isbn-10-and-13-check-digits` exists, links to the tool, and its worked examples (978-0-306-40615-7 → 0-306-40615-2; last digit 8 fails; 080442957X → 9780804429573; 979 has no ISBN-10) **recompute and match**. It does **not** state 10 uses/day, $1, or $4.99. The tool page itself links `/blog/validate-iban-vin-and-gtin-with-one-api-call` and `/blog/book-writing-toolbox`, not the ISBN post. FAQ conversion and check-digit text is accurate; the hyphenation FAQ is stale (see above).

## Completeness vs isbn.org / isbnsearch (6 Dec 2026)

- International ISBN Agency RangeMessage: fetched and compared (above). Official hyphenation source of truth.
- isbn.org / Bowker converter: HTTP 403 (Cloudflare challenge), same class of block as in #202. Not compared live.
- isbnsearch.org: HTTP 200. That site is a **catalog lookup**, not just a check-digit tool. This tool does not look up titles, and it discloses that a passing check digit does not prove the book exists. Complementary, not a substitute. No ISBN is sent to isbnsearch or another lookup API.
- Site Barcode Generator is Code 128 and general-purpose. This tool’s EAN-13 + book price add-on is the ISBN-specific graphic. Do not merge.

## Duplication / merge

Do not merge with #202 Copyright Page Maker or #203 EPUB Maker. They should **call** `analyzeIsbn` (the #202 form still uses a weaker checksum-only path). Do not merge with Barcode Generator, QR tools, or the other C39 book tools. This is the validator and hyphenator in the ladder; keep it separate and fix 979-0 plus the range table.

## Official / replay files in this pack

- `official/book.book.json` — guest Save at remain 0 (unmetered).
- `official/code-replay-isbn-9780306406157.{svg,png}` and `-addon.{svg,png}` — rendered from live source, not a site download. zbarimg: 9780306406157 and add-on 51499.
- Site SVG/PNG/CSV: not obtained (GATED).

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PASS | Live validator, conversion, hyphenation, bulk CSV, EAN-13 + add-on, book project. |
| 2 | Completeness vs competitors | PARTIAL | Stronger than a checksum-only widget (978/979 rule, full group table, barcodes). Weaker than a live RangeMessage and than catalog lookup (isbnsearch). 979-0 gap. isbn.org blocked (403). |
| 3 | Ease of use | PASS | Live result, Example, Bulk, clear fail text, typo set rejected. |
| 4 | Layout attractiveness | PASS | Status panel, hyphenated rows, barcode preview. Mobile 320/360 overflow 9/17 px. |
| 5 | Payment process | PASS | $1 / $4.99 shown. Quick Buy email modal. Stopped. No card. |
| 6 | Information is correct | FAIL | 979-0 ISMN marked Valid ISBN-13. Hyphenation stale vs live RangeMessage in 11 groups (wrong hyphens on 978-3 and 978-81). Check digits, 978 conversion, and blog examples match. |
| 7 | Indexing | PASS | Canonical, no noindex, SoftwareApplication + FAQPage. |
| 8 | SEO | PARTIAL | Title, H1, OG, $4.99 Offer fine. Locales stay English; /ar 404. No VideoObject. Tool page does not link the ISBN blog. Schema omits the $1 Day Pass. |
| 9 | Blog exists and is accurate | PARTIAL | Dedicated ISBN blog examples match. It does not state 10 uses/day or $1 / $4.99. The tool page links other posts instead. |
| 10 | YouTube video exists | FAIL | Channel footer only. |
| 11 | FAQ and usage guide | PARTIAL | Check-digit and conversion FAQs are right. Hyphenation FAQ (“English groups and several large groups”) does not match the 287-group table. |
| 12 | Video shows current capabilities | N/A | No video to review. |
| 13 | Storage works | PARTIAL | .book.json stays on the device and stores isbn13. Save is not metered and works at 0 remaining. |
| 14 | Sharing works | N/A | No in-tool project share. “Share this tool” is site chrome. |
| 15 | Downloads work | PARTIAL | Cap at 0 for SVG/PNG/CSV, confirmed. Official files GATED. Code-replay barcodes scan. |
| 16 | Usage count is correct | PARTIAL | Copy/SVG/PNG/CSV cap at 0, confirmed. One-use-per-visit UNVERIFIED-GATED. Save unmetered at 0. Ctrl+P not capped. |
| 17 | Categorization within its section | PASS | Publishing and Print Makers; related chips include other book tools. |
| 18 | Correct section of the site | PASS | Professional, 10/day, $1 / $4.99. Not a Workflow product. |
| 19 | AI need and demand | N/A | Not an AI tool. Demand for ISBN validation is real. |
| 20 | Not full-featured — merge? | PASS (keep separate) | Do not merge with #202, #203, or Barcode Generator. Fix 979-0 and refresh RangeMessage. |
| 21 | Not useful — remove? | PASS (keep) | Useful validator. Do not remove. |
| 22 | Duplicates | PASS | Shared helper with #202/#203; this is the UI that actually uses it. Not a duplicate of the Code 128 generator. |

## Owner questions (not legal advice)

1. Should a 979-0 number be rejected or clearly labelled as an ISMN, not “Valid ISBN-13,” in line with the International ISBN Agency prefix assignment?
2. Should the hyphenation table be regenerated from the live RangeMessage on a short cadence, so a 978-3 or 978-81 number is not given the wrong hyphens?
3. The hyphenation FAQ still says the tool covers “the English groups and several large groups.” Should it describe the full 287-group table and the dated RangeMessage?
4. The ISBN blog’s worked examples match, but it does not state 10 trial uses/day, $1 Day Pass, or $4.99 monthly. Should those be added, and should the tool page link that post?
5. Save book project currently works at 0 remaining and does not use a trial use. Should it follow the same one-use-per-visit rule and cap dialog as Copy?
6. There is no Print button, and Ctrl+P at 0 remaining does not show the cap dialog. Is that intended because the result is already on the page?
7. When remain ≥ 1, should a first SVG/PNG click be checked for a double `usage.log` (`logUsageNow` plus ToolPage `downloadBlob`), and should the trial mark stay out of the barcode and quiet zones?

## Engines and cites in this pack

- Live JS under `live/js/` (ToolPage mega-chunk omitted). Sources under `src/`.
- RangeMessage XML, ISBN blog, and IBAN/VIN blog under `cites/`.
- Analysis: `analysis/offline-analyze.json`, `analysis/range-diff.json`, `analysis/hyphen-examples.json`, barcode SVG/PNG.
- Playwright: `scripts/px208.js`, `scripts/px208-ff-official.js`; logs `now/run.json`, `now/run-ff-official.json`.
