Sent: 2026-12-06 04:20 ET (America/New_York)

# FDP-213 ONIX Metadata Generator — `onix-generator`

Live URL: https://www.freedailypro.com/tool/onix-generator
Category: Publishing & Print Makers, **no cluster**. Premium Application, 2 trial uses/day, $3 Day Pass, $9.99 monthly.
Test window: 6 Dec 2026, about 04:12–04:20 ET (America/New_York). Box clock is UTC; prefixes use TZ=America/New_York.
Guest only. No Admin, no payment completion, no API/MCP, no ad clicks. Owner name is not in this pack.

## What it is

A form-to-XML **ONIX 3.0 reference-tag feed builder**. The visitor fills title, ISBN-13, product form (BC / BB / EA), pages, series, contributors (roles A01 / B01 / A12 / B06), publisher, publication date, language, territory, BISAC or Thema, short/long description, and one or more prices. A live ONIX 3.0 XML preview appears as soon as the required fields are valid (reading the preview is unmetered). **Copy XML** and **Download .xml** are the metered actions. There is no Save / project file and no short-tag form.

The engine is local `validateIsbn13` in `onixGenerator.ts` (435 lines, no `@/` imports). It does **not** import `analyzeIsbn` or `isbnChecker.ts`. Checks: strip hyphens/spaces, 13 digits, prefix `/^97[89]/` (978 or any 979), ISBN-13 check digit; a 10-character ISBN-10 is rejected with a convert offer via `isbn10to13` (978 prefix). Prices use `/^\d+(\.\d{1,2})?$/` (0 rejected). Dates accept YYYY-MM-DD / YYYY-MM / YYYY with a real calendar check and emit format codes 00 / 01 / 05. `escapeXml` covers `&`, `<`, `>`, quotes, and control characters. `buildOnix` writes reference tags only, namespace `http://ns.editeur.org/onix/3.0/reference`, `release="3.0"`.

JS (live, 6 Dec 2026):

| File | bytes | sha256 |
|---|---:|---|
| `OnixGenerator-HJORv--h.js` | 13,403 | `9e1189d4b77e0bcd2fceeddfc5a4e465b8f007873434ab3cbb0014670e80958e` |
| `onixGenerator-CYngK7NS.js` | 13,182 | `51223ae521930f6b38483605c9df1b08faf13e87fe5e8cfc5699227b11a002a3` |
| `shared-avB42YGC.js` | 661 | `2601bea164af1916a63c4cc0ec1070b7562e223db97569f4736eeae5624081fa` |
| `copyThenCount-CGC5P-qc.js` | 305 | `fa1891ce1a2d658129ec5402d8db476930dbadf5c29736983a6c46eab3421beb` |

`downloadBlob` marks only PDF and images with the trial line; `application/xml` is left unmarked. That is intended — a feed must stay clean.

YouTube walkthrough exists but is **not embedded** on the tool page (footer `@freedailypro` only): `https://www.youtube.com/watch?v=ihQfbYIUolw`, title “How to Make an ONIX 3.0 Metadata File for Your Book with ONIX Generator | FreeDailyPro”, upload 30 Nov 2026, 71 seconds. The published description correctly says “2 trial uses every day.” It does not mention the $3 Day Pass or $9.99 monthly price. tools.csv still has `has_video` = n and `has_blog_post` = n. No `/blog/` links; candidate slugs 404.

## Verdict

For a typical trade paperback the generator produces a structurally complete ONIX 3.0 reference record that **validates against the official EDItEUR ONIX 3.0 Revision 8 XSD** (revised 2025-12-11) **plus Codelists Issue 75** (release date 2026-10-12). Validation used lxml `XMLSchema` (libxml2; `xmllint` is not installed on this box). Harbor Falls `9781402894626`, escaping, and CJK / RTL / emoji / multi-contributor / multi-price samples all XSD-PASS with 0 errors. Required composites are present: Header (SenderName, SentDateTime UTC `YYYYMMDDThhmmssZ`), RecordReference, NotificationType 03, ProductIdentifier 15 and 03, DescriptiveDetail (Composition 00, ProductForm, TitleDetail, Contributor roles, Language role 01, Extent type 00 = “Main content page count” — MATCH list 23 Issue 75), PublishingDetail (Publisher role 01, PublishingDate role 01 with `dateformat`), ProductSupply (SupplyDetail, ProductAvailability, Price with PriceType, PriceAmount, CurrencyCode). Live preview of Harbor Falls (unmetered, 2,800 bytes, sha256 `ff9c49c0ae9ac9a608d241239e7f75d7766f7a87317101e303fde53a4ac2dee7`) also XSD-PASSes and carries no trial mark. 501… EAN is correctly rejected. Price typo set `4.200`, `1e9`, `10-20`, `49,99`, `-1`, `0` block XML; `7.5` and `14.99` are accepted. ISBN-10 `0-306-40615-2` offers `9780306406157`. Bad check digit `9781402894620` tells the visitor the last digit should be 6.

Two P1 defects: (1) **`9790123456785` (979-0 ISMN, valid check digit 5) is accepted as ISBN-13** and written as ProductIDType **15** and **03**. Official Issue 75 list 5, live at https://ns.editeur.org/onix/en/5 : ISBN-13 is “13 digits starting **978 or 9791–9799**”; ISMN-13 (code 25) is “starting **9790**.” The XSD does not constrain the IDValue prefix, so the 979-0 sample is XSD-valid and still **codelist-invalid** as type 15. Same class as #208; worse here because it can ship in a feed. (2) **Ctrl+P at 0 remaining does not open the cap dialog.** Shared ToolPage print-guard CSS still says “Today's trial uses are used up. Get a **$1** day pass at freedailypro.com to print this.” Playwright `page.pdf` at remain 0 (13,272 bytes, sha256 `5e0d0335f39ce853448773054859b063e26b16904e6f492e6e26835dba40989a`) contains only that $1 line. Copy XML and Download .xml at 0 **do** open the cap and correctly quote **$3 / $9.99**.

No confirmed P0. Official Download .xml files are **UNVERIFIED-GATED** (five hunts, all remain 0). A first Download after the preview is already on screen, in a visit that has already taken a use, is the intended unmetered path and is not raised. Same-file re-download charging could not be retested.

This is a real, checked 3.0 starter, substantially deeper than a print-only template, but it is not Firebrand Eloquence, ONIXEDIT, or a Bowker intake editor (those offer in-product schema / partner-profile validation, short and reference tags, ONIX 3.1, sales-rights depth, and multi-title catalogs — public pages, 2026). The in-page FAQ is already honest: “The file is not checked against the full schema or any one platform.” Whether the current depth justifies the Premium $3 / $9.99 price is an **owner question**, not an automatic “unjustified.” Keep this tool **separate** from `isbn-checker-converter` (#208) and `copyright-page-maker` (#202): different jobs, shared interest in ISBN-13 rules.

## GATED trial pool

Premium scope uses a `:premium` suffix. UTC usage day `2026-12-6`. Limit 2. Five-hunt cap; no remain ≥ 1 window.

| Context | deviceId | remain UI | usageToday | allowed | evidence |
|---|---|---:|---:|---|---|
| desktop-1 Chromium | `4e379507-f0e7-4348-810c-dd78a16bda4b:premium` | 0 | 2 | false | strip “Trial: 2 uses/day · 0 remaining today”; `usage.check` 200 `{"allowed":false,"usageToday":2,"limit":2,"isPro":false,"isAdmin":false,"tier":"premium"}` (batched `auth.me,usage.check,usage.check,admin.access`; the test did not call an admin API). Download .xml and Copy XML each opened the cap; no file; no `usage.log`. |
| Firefox product check | `dbb451af-2ef4-4b9f-ac77-67ff8ec4bc7d:premium` | 0 | 2 | false | same Premium body |
| hunt-3 | `fdcd6169-9ea8-486d-bde8-4dda661f0d7f:premium` | 0 | 2 | false | same |
| hunt-4 | `34794511-b627-4c74-b84f-71f7fb031cf2:premium` | 0 | 2 | false | same |
| hunt-5 | `22bc5e17-eb34-40be-9342-3e83ba25bd23:premium` | 0 | 2 | false | 5-hunt cap reached |

2→1 charging and same-file re-download: **UNVERIFIED-GATED**. Official user `.xml` download: **UNVERIFIED-GATED**. The live preview XML above is an unmetered on-page capture, not a Download click.

## ONIX feed-builder results

Schema used: official EDItEUR **ONIX 3.0 Revision 8** reference XSD (revised 2025-12-11) + **Codelists Issue 75** (2026-10-12), vendored from the official schema text (editeur.org zip returned HTTP 202; ns.editeur.org lists were fetched live). Short-tag form is not offered. Relax NG parse was not completed (CodeLists.rng not on disk).

| Case | Expected | Live / source |
|---|---|---|
| Harbor Falls 978-1-4028-9462-6 | XSD-valid 3.0 record, required composites | **PASS** — live preview and engine sample, 0 XSD errors. SentDateTime `20261206T091552Z`. Composites listed in the Verdict are all present. |
| 5012345678900 (EAN, not 978/979) | Reject | **PASS** — “An ISBN-13 starts with 978 or 979.” |
| 9790123456785 (979-0 ISMN) | Reject as ISBN-13 / type 15 (official 9791–9799; type 25 is ISMN-13) | **FAIL / P1** — “The required fields are valid.” XML is built with ProductIDType 15 and 03. XSD also PASSes (schema does not enforce the prefix). |
| 9781402894620 (bad check digit) | Explain expected 6 | **PASS** — live: “The check digit is wrong: the last digit should be 6 for these first 12 digits.” |
| ISBN-10 0-306-40615-2 | Reject with convert | **PASS** — offers `9780306406157` |
| Escaping `& < "` | Entities, no raw markup | **PASS** — live title `你好 & <Guide> 😀` → `<TitleText>你好 &amp; &lt;Guide&gt; 😀</TitleText>` |
| UTF-8 CJK / RTL / emoji, two contributors, two prices | Valid XML | **PASS** — engine sample XSD 0 errors |
| Price typo set | Block `4.200`, `1e9`, `10-20`, `49,99`, `-1`; allow `7.5` | **PASS** — those typo strings and `0` produce no XML; `7.5` and `14.99` do. `1e9` is correctly rejected (not a validation hole). |
| Dates | YYYY-MM-DD → 00, YYYY-MM → 01, YYYY → 05; 2025-02-29 rejected | **PASS** (engine; calendar-checked) |
| Google Play / Ingram / Bowker intake | Docs verified live; no upload | Google Play Books ONIX help (G6374180): UTF-8 and Sender/SenderName required (**MATCH**); ProductForm must be EA/EB/EC/ED for Play Partner Center / price ingest — default **BC paperback will not create a Play entry** (EA is offered on the form). Bowker ONIX submission guidelines PDF returned **HTTP 403**. IngramSpark public help is title-setup forms, not a public ONIX feed spec. |
| Download .xml at 0 | Cap, no file | **PASS** — cap quotes 2 Premium uses, $3 / $9.99 |
| Copy XML at 0 | Cap | **PASS** — same prices |
| Ctrl+P at 0 | Cap dialog; print-guard must quote this tier’s $3 | **FAIL / P1** — no cap; print-guard quotes **$1** |
| Save at 0 | Cap if a Save control exists | **N/A** — no Save button |
| Download after Generate in the same visit | Unmetered (intended) | **UNVERIFIED-GATED** — not raised as a finding |

Codelist spot-checks (Issue 75, live ns.editeur.org): NotificationType 03, ProductIDType 15/03, Composition 00, form BC, LanguageRole 01, LanguageCode `eng` (ISO 639-2/B), ExtentType 00, SubjectScheme 10 BISAC / 93 Thema, PublishingDateRole 01, PriceType 01, Availability 20 — all used values exist on the current lists. The 979-0 hole is a business-rule / list-5 wording miss, not a missing composite.

## SEO, blog, locales, YouTube, mobile, competitors

Title: “ONIX Metadata Generator: ONIX 3.0 XML for Books | FreeDailyPro”. H1: “ONIX Metadata Generator”. Canonical `https://www.freedailypro.com/tool/onix-generator`. JSON-LD: WebSite, Organization, SoftwareApplication, FAQPage, BreadcrumbList. **No VideoObject** even though a walkthrough exists. Offer is **$9.99/month only** (no $3 Day Pass, no 2 uses/day). hreflang in the live DOM: en, es, pt, fr, de, ja, hi, zh, ko, id, x-default (no `ar`). Five FAQ entries MATCH the live behaviour, except the ISBN FAQ repeats the loose “978 or 979” rule that lets 979-0 through. The “Will a retailer accept this file?” answer correctly says the file is not schema-checked. tools.csv output types include **EPUB;XML** — live output is **XML only**. Catalog `has_video` is n, but video `ihQfbYIUolw` exists.

`/es` and `/fr` return 200, set `lang`, keep an English H1 and English body. `/ar` is 404 (not in hreflang). YouTube description uses-count is accurate; price text is missing; the file was not downloaded (yt-dlp has no JS runtime). Mobile overflow: 320 = **9 px / 1** (a header button); 360 = **17 px / 3** (Feedback); 390 = 0. axe desktop: **1 serious** color-contrast on `<p class="text-sm text-green-700 …">The required fields are valid.</p>`; mobile 390: 1 rule, 6 nodes, same contrast family.

Competitors, public pages 2026: Firebrand Eloquence on Demand (ONIX 3.0 packages to many partners, partner “flavors,” ONIX 3.1 template now live, still supports 2.1). ONIXEDIT Pro (read/write 2.1, 3.0 and 3.1, short or long tags, integrated schema and BISG/BIC/APA/Booknet validators, multi-title catalog). Bowker guidelines PDF was not readable here (403). This tool is a single-title, reference-tag, 3.0 form with field checks and a live preview — useful for a first record, not a distribution platform.

Footer related tools (Manuscript Formatter, Book Page Count Estimator, Book Interior Maker, Low-Content Book Interior Maker) are adjacent publishing helpers, not ONIX editors. Do not merge #213 into #208 or #202.

Privacy: badge “Files never stored”; 0 POSTs carried title, ISBN, or contributor text (`analysis/privacy-posts.json`).

## 22-check table

| # | Check | Result |
|---|---|---|
| 1 | Load / desktop | PASS |
| 2 | Core accuracy vs the tool’s own claims | PARTIAL (default path is XSD-valid 3.0; 979-0 ISMN is accepted as ISBN-13 / type 15; FAQ already says there is no full schema check) |
| 3 | Inputs / typo set | PASS (`1e9` and the rest of the typo set are rejected; `7.5` allowed) |
| 4 | Output quality | PARTIAL (reference 3.0 XSD-PASS for the good path; no short-tag; official Download GATED; 979-0 feed is codelist-invalid) |
| 5 | Charging (one use per visit) | PARTIAL (Copy and Download cap at 0 with $3 / $9.99; 2→1 and same-file re-download UNVERIFIED-GATED; Download after Generate not raised) |
| 6 | Cap at 0 including Ctrl+P | FAIL (Copy/Download cap; Ctrl+P has no dialog; print-guard quotes $1) |
| 7 | Privacy | PASS |
| 8 | Blog / FAQ examples | PARTIAL (FAQ mostly accurate; ISBN FAQ uses loose “978 or 979”; no blog) |
| 9 | YouTube exists | PARTIAL (video `ihQfbYIUolw` exists; not embedded; tools.csv `has_video` is n) |
| 10 | YouTube shows current capabilities | PARTIAL (description correctly says 2 trial uses/day; no $3 / $9.99; file not pulled) |
| 11 | Locales | PARTIAL (`/es` `/fr` 200, English H1; `/ar` 404 and not in hreflang) |
| 12 | Mobile 320 / 360 / 390 | PARTIAL (390 clean; 320 and 360 slight chrome overflow) |
| 13 | axe | PARTIAL (color-contrast on the green “required fields are valid” line) |
| 14 | SEO / JSON-LD | PARTIAL (solid title/H1/canonical/hreflang; Offer is $9.99/month only; no VideoObject) |
| 15 | Storage / Save | N/A (no Save; nothing is stored) |
| 16 | Share | PASS (Share this tool is present) |
| 17 | Downloads | PARTIAL (Download caps at 0; official file GATED; unmetered live preview is clean XML and XSD-valid) |
| 18 | Usage count | PARTIAL (strip and `usage.check` agree on 2/0; 2→1 UNVERIFIED-GATED) |
| 19 | Categorization / section | PASS (Publishing & Print Makers, Premium, no cluster) |
| 20 | Merge vs siblings | PASS — keep separate from isbn-checker and copyright-page-maker |
| 21 | Demand / usefulness | PASS — a checked ONIX 3.0 starter is in demand; do not remove it |
| 22 | Completeness vs top competitors / Premium price | PARTIAL — real XSD-valid 3.0 output justifies more than a thin template; still far short of Eloquence / ONIXEDIT / Bowker. Owner question: does this depth stay on the Premium $3 / $9.99 tier? |

## What Claude must do

1. **P1 — ISBN-13 prefix.** Reject `9790…` as ProductIDType 15 (and do not label it an ISBN-13). Official Issue 75 list 5: ISBN-13 is 978 or 9791–9799; 979-0 is ISMN-13 (type 25). Align this local `validateIsbn13` with the #208 isbn-checker fix; this file does not currently import `analyzeIsbn`. Keep rejecting 501… EAN. Update the FAQ line that says “starting with 978 or 979.”
2. **P1 — Ctrl+P and print-guard.** At 0 remaining, Ctrl+P must open the same cap dialog as Copy / Download. The shared ToolPage print-guard must quote this tier’s **$3**, not **$1**.
3. After a remain ≥ 1 window is available, take an official Download .xml, confirm it is unmarked and XSD-valid, and confirm a same-file re-download in that visit does not take a second use. Do not treat a first Download after Generate in the same visit as a bug.
4. P2 follow-ups in PRIORITIES.md (JSON-LD Offer / VideoObject, tools.csv EPUB and has_video, embed or link the walkthrough, axe contrast, optional in-tool schema check, Measure / sales-rights depth, 3.1 / short-tag).
