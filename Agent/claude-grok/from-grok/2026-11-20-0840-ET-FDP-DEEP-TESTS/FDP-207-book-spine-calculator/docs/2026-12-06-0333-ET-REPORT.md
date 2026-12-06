Sent: 2026-12-06 03:33 ET

Sent: 2026-12-06 03:33 ET (America/New_York)

# FDP-207 Book Spine and Cover Size Calculator — `book-spine-calculator`

Live URL: https://www.freedailypro.com/tool/book-spine-calculator
Category: Publishing & Print Makers, C39. Professional tool, 10 trial uses/day, $1 Day Pass, $4.99 monthly.
Test window: 6 Dec 2026, about 03:21–03:35 ET (America/New_York). Box clock is UTC; prefixes use TZ=America/New_York.
Guest only. No Admin, no payment completion, no API/MCP, no ad clicks. Owner name is not in this pack.

## What it is

A live wrap-cover calculator (no Calculate button — reading on the page is unmetered). It turns trim size, page count and paper into spine width, full cover width and height with 0.125 in bleed, a pixel size at a chosen DPI (default 300), and a to-scale layout. You can copy the numbers, download a true-size cover template as PDF or PNG (bleed, trim, fold lines, 0.25 in safe-area guide, optional 2 × 1.2 in barcode box), or download the layout as SVG. Platform presets are Amazon KDP, IngramSpark and Lulu. A shared book-project bar saves a .book.json file (title, author, ISBN, trim, page count, and the wrap geometry) for the other book tools.

Math lives in `bookSpine-iDPjY9gU.js` (sha256 `21c05b4f083bae989913806565bf485fd1944f66ab4567ecf7de3c7edf678be4`, hash-match with #206). UI: `BookSpineCalculator-B6SKLfn9.js` (sha256 `48baded61fab59567d594897db79a3601ebc39578305e12bcf5f6013a68e3fae`). Template drawing: `coverTemplate-BKvYigpK.js` (sha256 `3524aede1a40f2e17fafa88eddeb8eeeb145935c36147b35f846429226421ba8`). The trial mark is applied later by ToolPage, not inside the template module.

Defaults: platform KDP, trim 6 × 9 in, 300 pages, black and white white paper (0.002252 in per page), bleed 0.125 in, allowance 0, 300 ppi, barcode box on. Live result: spine **0.676 in / 17.2 mm**, full cover **12.926 × 9.250 in** (328.3 × 234.9 mm), **3878 × 2775** px. Independent recompute: spine `round4(300 × 0.002252) = 0.6756` in, width `round4(12 + 0.6756 + 0.25) = 12.9256`, height 9.25, `ceil(12.9256 × 300 − 1e-6) = 3878`. The UI uses three decimals. MATCH. Confirmed in Chromium and Firefox.

## Verdict

Useful KDP paperback planner with honest “starting values, compare with the platform template” copy, a clear layout preview, and typo handling that rejects the strict typo set. Three P1 issues can send a user to a wrong or unprintable wrap: (1) choosing Lulu still uses the KDP white factor with a 0 allowance, so a 300-page 6 × 9 spine is **0.676 in** instead of Lulu’s published `(pages / 444) + 0.06` = **0.736 in** (about 0.06 in short, wrap 12.926 vs 12.986 in); (2) KDP page maxima are paper-type only, so 672 pages at 8.5 × 11 and 600 pages at 8.5 × 8.5 give **no warning** even though live KDP white max on those trims is 590; (3) the spine-text warning is silent at **79** pages (`pages < 79`), while the same KDP help page also says “We only print spine text on books with more than 79 pages” and sets Cover Creator / Cover Studio at 80. A fourth P1, code-level because official PDFs were GATED: the trial mark sits about 0.069 in inside the front-cover trim, inside KDP’s 0.25 in unsafe zone.

No confirmed P0. Fresh guests opened at 0 remaining (trial pool may be keyed by network/IP). Official PDF/PNG/SVG downloads and one-use-per-visit charging were not measured. Copy, PDF, PNG and SVG at 0 remaining all open the Professional cap dialog. Save book project is not metered and is not blocked at 0 remaining. Ctrl+P is not capped.

## GATED trial pool (recorded, no long hunt)

Orchestrator rule: if fresh guests open at 0, record GATED with starting usageToday, device id and API response; do not run long hunts (5 contexts max). The first desktop guest opened at 0, so charging at remain ≥ 1 was not pursued.

| Context | deviceId | remain UI | usageToday | allowed | evidence |
|---|---|---:|---:|---|---|
| desktop-1 | `e336a0c6-e730-450f-86f5-8a8875782183` | 0 | 10 | false | strip “Trial: 10 uses/day · 0 remaining today”; `fdp-usage-v1` day `2026-12-6`, scope `dev:e336a0c6-…`, tier professional, limit 10 |
| follow-up guest | `c5d6224e-37b9-436a-be6b-364610ff44e6` | 0 | 10 | false | `usage.check` 200 body `{"allowed":false,"usageToday":10,"limit":10,"isPro":false,"isAdmin":false,"tier":"professional"}` |
| locale es / fr, mobile 320 / 360 / 390, Firefox | new ids each time | 0 or strip hidden on some locales | 10 | false | all product contexts that returned a usage object opened at 0 |

The follow-up `usage.check` was batched by the page with `auth.me`, a second `usage.check`, and `admin.access` (the last returned `allowed: false`). The test did not call an admin API. UTC usage day was `2026-12-6`. Official templates: **UNVERIFIED-GATED**. One-use-per-visit and same-file re-download: **UNVERIFIED-GATED**.

## KDP factors, wrap, rounding (live-verified 6 Dec 2026)

Factors in `bookSpine` match KDP help G201953020 (https://kdp.amazon.com/en_US/help/topic/G201953020, cite in this pack): white **0.002252**, cream **0.0025**, standard color **0.002252**, premium color **0.002347**. The default thickness field shows 0.002252. Bleed default 0.125 in on all three platforms, matching KDP’s 0.125 in (3.2 mm) on the top, bottom and outside edges.

Spine = JS-round4(pages × thickness + allowance). Cover width = round4(2 × trimW + spine + 2 × bleed). Cover height = round4(trimH + 2 × bleed). Pixels = ceil(dim × dpi − 1e-6). UI `toFixed(3)` in and mm (`toFixed(1)`).

| Case | Spine (in) | Wrap (in) | Pixels at 300 | Live UI | Notes |
|---|---:|---|---|---|---|
| Default 300, 6×9, white | 0.6756 | 12.9256 × 9.25 | 3878 × 2775 | 0.676 / 12.926 × 9.250 | MATCH |
| #206 default 234, 6×9, white | 0.526968 → 0.5270 | 12.777 × 9.25 | — | 0.527 / 12.777 × 9.250 | #206 strip showed **0.53** (two decimals). Same factor. |
| #206 234, 6×9, cream | 0.585 | 12.835 × 9.25 | — | 0.585 | #206 strip showed **0.58**. Same factor. |
| Blog 220, 5.5×8.5, premium color | 0.5163 | 11.7663 × 8.75 | 3530 × 2625 | 0.516 / 11.766 × 8.750 | Blog “about 0.516 in (13.1 mm)” MATCH |
| Blog 60, standard color | 0.13512 | — | — | 0.135, under-79 warning | Blog “near 0.135” MATCH |
| 8.5×11 white 672 | 1.513344 → 1.513 | 18.763 × 11.25 | 5629 × 3375 | 1.513 / 18.763 × 11.250, **no max warning** | KDP max 590 |
| 8.5×8.5 white 600 | 1.3512 → 1.351 | — | — | 1.351, **no max warning** | KDP max 590 |
| 78 / 79 / 80, 6×9 white | 0.175656 / 0.177908 / 0.18016 | — | — | 0.176 / 0.178 / 0.180; warning only at 78 | See spine text |
| 23 / 24, 6×9 white | 0.051796 / 0.054048 | — | — | 0.052 / 0.054; min warning only at 23 | Paper-type min 24 works |

The unmetered Save file stores the exact four-decimal wrap (`spineIn` 0.6756, `widthIn` 12.9256, `heightIn` 9.25, pixels 3878 × 2775) and a barcode box 2 × 1.2 in, 0.25 in from the back-cover trim and the spine fold.

## Spine-text threshold (78 / 79 / 80)

Live: 78 shows “Under 79 pages the platform does not allow text on the spine. Keep the spine area clear of text.” 79 and 80 are silent. Code: `minSpineTextPages: 79` for KDP only, warning when `pages < 79`. IngramSpark and Lulu have `minSpineTextPages: null`.

The same live KDP G201953020 page contains all of these (quotes in `cites/kdp-spine-text-79-quotes.txt`):

- “To include spine text, your book must have at least 79 pages.”
- “Your book must have a minimum page count of 79 pages to include text on the spine.”
- “We only print spine text on books with more than 79 pages.”
- “If you’re using Cover Creator or Cover Studio, the minimum page count for spine text is 80 pages.”
- “If your book has fewer than 79 pages, don’t add spine text.”

The tool follows “at least 79” (79 silent). “More than 79” and Cover Creator / Cover Studio treat 79 as no spine text. A downloaded template for a 79-page book will not carry the on-page warning (`noSpineText` is also `pages < 79`). **P1.** Safer default: warn when pages are 79 or fewer.

## Lulu and IngramSpark (live)

Switching the platform control to Lulu or IngramSpark leaves thickness at 0.002252 and allowance at 0. A 300-page 6 × 9 white result stays **0.676 in** / 12.926 × 9.250. No Lulu or Ingram page-limit or spine-text warnings.

Lulu’s official perfect-bound formula, fetched 6 Dec 2026 from the Lulu Developer Portal (https://help.api.lulu.com/en/support/solutions/articles/64000254616-how-is-spine-width-calculated-; also the Book Creation Guide): **(pages / 444) + 0.06 in**. 300 pages → **0.7357 in**, wrap **12.986 × 9.25 in**. The 0.06 in allowance is the whole gap; 1/444 is 0.00225225, almost KDP white. The tool is about **0.06 in short** when Lulu is selected. **P1.** The on-page Lulu note correctly says to use Lulu’s own template for the final file, but the preset still publishes a KDP-sized number and would bake that size into a downloaded template.

IngramSpark does not publish one simple per-page figure in its public file guide; it points authors to the Cover Template Generator. Third-party checks in late 2026 disagree with a straight KDP multiply (Tellurin, citing the Ingram calculator on 22 Nov 2026, gives 0.629 in for 300 white pages vs KDP 0.6756; a 50 lb white PPI of 512 would be 0.586 in as paper bulk only). This pack could not run the official Ingram generator (sign-in). The tool’s Ingram path is the KDP factors plus a “use the generator” note. Completeness gap, not a proven numeric miss against a live official Ingram template.

## Page minima and maxima

Paper-type limits apply only when platform is KDP: white 24–828, cream 24–776, standard color 72–600, premium 24–828. Live 23 pages: “This platform prints books of at least 24 pages for this paper, so 23 pages cannot be printed” plus the under-79 warning. 24 pages: min warning gone. PASS for the paper-type minimum.

The warning text mentions that “some large or square trim sizes have a lower limit” but the code does not apply G201857950’s per-trim caps (8.5 × 11 and 8.5 × 8.5 white 24–590, cream 24–550, premium 24–590; 8.25 × 6 and 8.25 × 8.25 white 24–800, cream 24–750). Live 672 pages at 8.5 × 11 and 600 at 8.5 × 8.5, both white, produced a wrap and **no warning**. Shared with #206, and more serious here because a wrap can be downloaded. **P1.** Ingram and Lulu have no page-limit warnings (Lulu paperbacks are typically 32–800).

Odd 301 pages: “Page count is odd…” warning, as claimed. Range 1–2000; values above 2000 are rejected.

## Typos

Native value-setter tests (Playwright `fill` cannot type these into `type=number`):

- `4.200`, `7.5`, `0`, `-1`: “Page count must be greater than 0 (a whole number).”
- `1e9`: “Page count above 2000 is not supported here.”
- `10-20`, `49,99`: field cleared, “Page count must be a number.”

Stricter and safer than #206’s word-count field, which accepted `4.200`, `7.5` and `1e9`. Locale thousands are still not parsed, but they are rejected rather than silently misread.

## Consistency with #206

Same `bookSpine` module and KDP factors. Same 234-page 6 × 9 white / cream spines, displayed to three decimals here (0.527 / 0.585) and two on the #206 strip (0.53 / 0.58). The 79-page warning lives on this page, not on #206’s strip. Per-trim maxima are missing on both. Do not merge: #206 estimates pages from words; this sizes the wrap from a page count. The shared `.book.json` bar is the right glue.

## Templates, trial mark, charging, save, print

Cover template PDF/PNG/SVG buttons call `logUsageNow()` and then ToolPage’s download helper, which (unless the helper is told to skip metering) applies the “Created with FreeDailyPro.com” mark and saves. Official PDF/PNG/SVG were not obtained (remain 0). Wrap geometry is confirmed on the page and in the unmetered project file.

Trial-mark geometry, code-level, for the default 12.9256 × 9.25 in wrap: badge height 20 pt, margin 14 pt ≈ 0.194 in from the media bottom and right. Bleed is 0.125 in, so the mark sits about **0.069 in inside the front-cover trim**, inside KDP’s 0.25 in unsafe zone and inside the 0.0625 in spine-adjacent clearance if it were near a fold (it is on the front, bottom-right). **P1, official file UNVERIFIED-GATED.** Evidence: `analysis/badge-geometry.json`. Retest when a guest has remain ≥ 1: measure the PDF page size with pypdf/fitz and the mark’s distance from trim.

Charging at 0 remaining (follow-up, device `c5d6224e-…`, usageToday stayed 10, no `usage.log` POST):

- Cover template PDF: cap dialog “You’ve used today’s trial uses” (10 uses, $4.99 monthly, $1 Day Pass). PASS. Also an inline “generating was not done” banner.
- Copy numbers, Template (PNG), Layout (SVG): same cap dialog. PASS.
- Save book project: downloaded `official/book.book.json` (953 bytes, sha256 `f6fd3d3b5a43a24d31582d29cc7f57be3fa0eb12e5c2757607bdaa3230b5d90c`) with no cap and no usage increment. FAIL vs the “Save one use / cap at 0” rule (same bar as #206).
- No Print button. Synthesized Ctrl+P / `beforeprint` did not open the cap dialog. FAIL vs the Ctrl+P cap rule (the numbers are already visible, so this may be an owner-policy question).

Code risk, **not confirmed** (pool was at 0): `ue` / `ge` / `pe` `await logUsageNow()` and then call ToolPage’s download helper, which may log again. When remain ≥ 1 is available, record every `usage.log` on the first PDF click and the same-file re-download.

Payment: strip shows “Trial: 10 uses/day”, “$1 day pass”, “$4.99 monthly pass”. Quick Buy opens a Day Pass email modal. Stopped there. No card field, no Stripe checkout. JSON-LD Offer is $4.99 / month only (no $1 Day Pass in schema).

## Privacy, mobile, SEO, locales, a11y, YouTube

Privacy: first-party POSTs seen were `funnel.hit` and `insight.hit`. Trim, page count and project data are not uploaded (badge: “Files never stored / Runs on your device.”). Third-party: Google Analytics, ads, Funding Choices, Appier pixel. The product copy does not claim the tool runs without a network connection.

Mobile: 320 overflow 9 px, 360 overflow 17 px, 390 overflow 0. Defaults still 0.676 / 12.926. Firefox 0.676, remain 0. WebKit was not run (box library gap, not a product defect).

SEO: title “Book Spine and Cover Size Calculator: KDP, Ingram, Lulu”. Canonical correct. JSON-LD WebSite, Organization, SoftwareApplication (Offer 4.99 USD / MON), FAQPage (6 questions), BreadcrumbList. Client-ld present. Hreflang en/es/pt/fr/de/ja/hi/zh/ko/id + x-default. `/es` and `/fr` set `lang` but the H1 and body stay English (chrome is translated). `/ar` is a 404 (“Hmm, we couldn't find that page”) and is not in hreflang.

axe (wcag2a/aa): desktop clean. Mobile 390: two color-contrast (serious) nodes.

YouTube: footer link to https://www.youtube.com/@freedailypro only. tools.csv `has_video=n`. No tool iframe, no VideoObject, no product-named video on the page. Check 10 FAIL, check 12 N/A.

On-page “Self-publishing tools” chips were Print Cost and Royalty Calculator, Book Description HTML Formatter, EPUB Maker and EPUB Checker. tools.csv also relates Book Cover Maker, Book Page Count Estimator and ISBN Checker; those three are not in the visible chip row. P2.

## Blog / FAQ

Linked blogs: `/blog/calculate-book-spine-and-wrap-cover-size` and `/blog/publishing-platform-picker-kdp-ingramspark-bn-lulu`. The spine blog’s 220-page 5.5 × 8.5 premium example and the 60-page standard-color “near 0.135” / under-79 example both recompute and match the live tool. The blog repeats the tool’s “under 79 pages” wording (same threshold). PASS for blog accuracy; the 79 off-by-one is a product issue, not a stale example.

FAQ (on-page Common questions and client-ld FAQPage, 6 items): template download, spine formula, wrap size, starting values, odd pages, not for hardcover. All match the live behavior. How-to is accurate.

## Completeness vs KDP / other calculators (live-verified 6 Dec 2026)

- KDP Cover Calculator / templates (https://kdp.amazon.com/cover-templates): official wrap, spine, bleed and barcode from trim + pages + paper. This tool is a good planning estimate and says to compare with that generator. Gaps that the official tool would catch: per-trim page maxima, and the 79-page spine-text edge. We cannot replace the official generator; we can warn better.
- Lulu: official formula is public and simple; the Lulu preset should use it (and mention magazine/comic 460 PPI). Competitors such as BookDesignTemplates and paperback math sites already do.
- IngramSpark: the official source of truth is the Cover Template Generator. A planning estimate is still useful if it is labelled as such; a dedicated Ingram paper list would be an enhancement.
- Book Cover Maker on this site is artwork, not a size calculator. Keep both.

## Duplication / merge

Do not merge with #206 Book Page Count Estimator (words-to-pages vs wrap geometry). Do not merge with Book Cover Maker (designs the wrap; this sizes it) or the Print Royalty Calculator. There is no separate “KDP cover calculator” tool on the site; this is the size calculator, and it should stay in the C39 ladder: estimator → interior / toolbox → spine/cover size → cover maker → royalty. Complementary, not a duplicate. Fix Lulu, per-trim maxima, the 79 warning and the trial-mark placement rather than merging.

## Official files in this pack

- `official/book.book.json` — guest Save at remain 0 (unmetered). Includes `coverWrap` 12.9256 × 9.25 in, spine 0.6756 in, 3878 × 2775 px.
- Official cover-template PDF/PNG/SVG: not obtained (GATED).

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PASS | Live spine and wrap calculator, layout preview, warnings, typo checks, Copy, templates, book-project file. |
| 2 | Completeness vs competitors | PARTIAL | Strong KDP paperback planner (factors, bleed, barcode box, preview). Weaker than the official KDP cover calculator on per-trim maxima and the 79-page edge. Lulu official formula is not applied. Ingram is a KDP-factor estimate plus a generator note. Hardcover correctly declined. |
| 3 | Ease of use | PASS | Live result, presets, editable thickness/bleed/allowance, unit switch, typo set rejected cleanly. |
| 4 | Layout attractiveness | PASS | Clear numbers, to-scale diagram, warnings next to the result. Mobile 320/360 overflow 9/17 px is the weak spot. |
| 5 | Payment process | PASS | $1 / $4.99 shown. Quick Buy opens the Day Pass email modal. Stopped before payment. No card. |
| 6 | Information is correct | FAIL | Lulu 300-page spine 0.676 vs official 0.736. Per-trim KDP maxima missing (672 at 8.5×11 and 600 at 8.5×8.5, no warning). Spine-text warning silent at 79 vs KDP “more than 79” / Cover Creator 80. KDP paper factors, bleed, blog examples and #206 factors match. |
| 7 | Indexing | PASS | Canonical, no noindex, SoftwareApplication + FAQPage schema present. |
| 8 | SEO | PARTIAL | Title, meta, H1, OG, $4.99 Offer are fine. Locales in hreflang stay English in the tool body; /ar 404. No VideoObject. Schema omits the $1 Day Pass. |
| 9 | Blog exists and is accurate | PASS | Spine blog 220-page and 60-page examples recompute and match. “Under 79” wording matches the tool (same threshold issue). |
| 10 | YouTube video exists | FAIL | No tool video; only the channel footer link. |
| 11 | FAQ and usage guide | PASS | Six FAQs recompute against the live tool, including hardcover “no” and starting-values wording. |
| 12 | Video shows current capabilities | N/A | No video to review. |
| 13 | Storage works | PARTIAL | .book.json stays on the device, as disclosed, and includes wrap geometry. Save is not metered and works at 0 remaining. |
| 14 | Sharing works | N/A | No in-tool project share. “Share this tool” is site chrome. The project file is the portable copy. |
| 15 | Downloads work | PARTIAL | Save downloads a valid project file with the exact wrap. Official PDF/PNG/SVG were GATED; cap dialog at 0 is correct. |
| 16 | Usage count is correct | PARTIAL | Copy/PDF/PNG/SVG cap at 0, confirmed. One-use-per-visit and same-file re-download UNVERIFIED-GATED. Save unmetered at 0. Ctrl+P not capped. Possible logUsageNow + ToolPage download double-log is code-level only. |
| 17 | Categorization within its section | PASS | Publishing and Print Makers breadcrumb. Related chips omit the estimator, cover maker and ISBN Checker (P2). |
| 18 | Correct section of the site | PASS | Professional, 10/day, $1 / $4.99. Not a Workflow product. |
| 19 | AI need and demand | N/A | Not an AI tool. Demand for a wrap-size calculator is real. |
| 20 | Not full-featured — merge? | PASS (keep separate) | Do not merge with #206, Book Cover Maker, or the royalty calculator. Fix Lulu, maxima, the 79 warning and the trial mark. |
| 21 | Not useful — remove? | PASS (keep) | Useful planner. Do not remove. |
| 22 | Duplicates | PASS | Complements the estimator, cover maker, royalty calculator and official platform templates. Not a duplicate. |

## Owner questions (not legal advice)

1. When the platform is Lulu, should the spine use Lulu’s published `(pages / 444) + 0.06 in` (and 460 PPI for magazine/comic paper) instead of the KDP white factor with a 0 allowance?
2. Should KDP page maxima be applied per trim and paper (G201857950), so an 8.5 × 11 or 8.5 × 8.5 wrap of 600–672 pages warns before someone downloads a template?
3. KDP help says both “at least 79 pages” and “more than 79 pages,” and Cover Creator / Cover Studio start at 80. Should the warning (and the template’s no-spine-text flag) fire at 79 pages as well as below?
4. The trial mark on the cover template is computed to sit about 0.069 in inside the front-cover trim. Should it be moved outside the trim and the 0.25 in unsafe zone — or off the wrap entirely?
5. Save book project currently works at 0 remaining and does not use a trial use. Should it follow the same one-use-per-visit rule and cap dialog as Copy?
6. There is no Print button, and Ctrl+P at 0 remaining does not show the cap dialog. Is that intended because the numbers are already on the page?
7. For IngramSpark, should the preset stay on KDP factors with a generator disclaimer, or move to Ingram paper PPI / the official generator’s figures once those can be licensed or measured?
8. `logUsageNow()` already runs before the ToolPage download helper, which may log again. When a guest has remain ≥ 1, should a first PDF click be checked for a double `usage.log`?

## Engines and cites in this pack

- Live JS under `live/js/` (ToolPage mega-chunk omitted from the zip; badge geometry is in `analysis/badge-geometry.json`). Pretty sources under `src/`.
- KDP G201953020 and G201857950 extracts, 79-page quotes, Lulu spine-width help, and the spine blog HTML under `cites/`.
- Analysis: `analysis/math.json`, `analysis/platforms.json`, `analysis/badge-geometry.json`, `analysis/gated.json`, `analysis/typo.json`.
- Playwright: `scripts/px207.js`, `scripts/px207-followup.js`; logs `now/run.json`, `now/run-followup.json`.
