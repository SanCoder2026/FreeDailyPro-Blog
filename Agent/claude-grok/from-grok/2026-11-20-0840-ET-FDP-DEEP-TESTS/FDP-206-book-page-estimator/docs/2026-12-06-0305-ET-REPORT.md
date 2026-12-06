Sent: 2026-12-06 03:06 ET

Sent: 2026-12-06 03:05 ET (America/New_York)

# FDP-206 Book Page Count Estimator — `book-page-estimator`

Live URL: https://www.freedailypro.com/tool/book-page-estimator
Category: Publishing & Print Makers, C39. Professional tool, 10 trial uses/day, $1 Day Pass, $4.99 monthly.
Test window: 6 Dec 2026, about 02:52–03:05 ET (America/New_York). Box clock is UTC; prefixes use TZ=America/New_York.
Guest only. No Admin, no payment completion, no API/MCP, no ad clicks. Owner name is not in this pack.

## What it is

A live calculator (no Calculate button — reading on the page is unmetered). It turns a word count or pasted text into an estimated even printed page count, a low-high range, words per page, a spine-width strip, and a KDP Amazon.com print-cost line. A second tab works backward from a target page count to words. A shared book-project bar saves a .book.json file (title, author, ISBN, trim, page count) for the other book tools.

Math lives in `bookPageEstimate-DIak_83k.js` (sha256 `09a0dc241d9336536409782912a3aee7c9dcaafcf9a9bf520100b488fb070bf9`). Spine factors live in `bookSpine-iDPjY9gU.js` (sha256 `21c05b4f083bae989913806565bf485fd1944f66ab4567ecf7de3c7edf678be4`). UI: `BookPageEstimator-C-12RBs-.js` (sha256 `3b1f7a15c8201045f39f99d50c4ab13e22a54ebc19f3c26e1fbcfc6d74fa3f82`).

Defaults: 80,000 words; 6x9 in; margins 0.75 / 0.75 / 0.875 / 0.625 (top/bottom/inside/outside); 11 pt Times New Roman; line spacing 1.3 (14.3 pt leading); char width 0.4 em; 5.7 characters per word; line fill 0.93; 90 words per paragraph, indented; 25 chapters, 8-line sink, start recto; 8 front + 2 back pages. Printed total is ceil-then-even. Range is plus/minus 5 percent on character width and characters per word, and plus/minus 0.25 page per chapter opening.

## Verdict

Useful and mostly honest at the default 6x9 novel case, with one-use-per-visit Copy working as designed. Two P1 issues can send a user to a wrong cover or an unprintable length: (1) KDP page maxima are paper-type only, so an 8.5x11 estimate of 672 pages gives no warning even though live KDP white max is 590; (2) the Print Royalty blog still quotes a stale 80,000-word result (228 / 256 / 282) instead of the live 210 / 234 / 258. A third P1: at matched typography, #201 Book Interior Maker produced 102 pages at 8.5x11 for 80,000 words, below the estimator's "likely" range of 118-148.

No P0. Official Copy and unmetered #201 previews were obtained as a guest. Save book project is not metered and is not blocked at 0 remaining. Ctrl+P is not capped.

## Live defaults (confirmed in Chromium and Firefox)

Estimated printed pages **234**, likely range **210 to 258**, about **413** words per page, spine about **0.53 in** white / **0.58 in** cream, KDP print cost about **$3.81** (regular trim; $1 + $0.012 x 234). Fonts at the same settings: Garamond **226** (202-250), Times **234** (210-258), Georgia **258** (232-284). All three match the on-page FAQ.

Pages-to-words, target **300**: **107,301** words (likely 96,369 to 121,076). Independent recompute of the typical figure matched exactly (107,301).

## #201 cross-check (unmetered Build, remain 0, no Download)

Same 80,000-word, 25-chapter manuscript; typography locked to the estimator (Times or Helvetica, 11 or 12 pt, line spacing 1.3, margins 0.75/0.75/0.875/0.625, chapters start recto). Estimator front/back set to 2+0 to match #201 title + copyright. Preview line "Page 1 of N" plus the summary "N pages".

| Case | Estimator typical | Likely range | #201 actual | In range? | Delta vs typical |
|---|---:|---|---:|---|---:|
| 6x9 Times 11 pt | 226 | 202-250 | 202 | Yes (exactly the low bound) | -24 (-11%) |
| 6x9 Times 12 pt | 262 | 234-290 | 251 | Yes | -11 (-4%) |
| 5.5x8.5 Times 11 pt | 262 | 236-290 | 251 | Yes | -11 (-4%) |
| 8.5x11 Times 11 pt | 134 | 118-148 | 102 | **No** (16 below low) | -32 (-24%) |
| 6x9 Helvetica 11 pt | 246 (sans 0.44 em) | 220-272 | 202 | **No** (18 below low) | -44 (-18%) |

6x9 and 5.5x8.5 stayed inside the published range; the typical figure ran high, and at 6x9 11 pt the real layout sat on the low bound. 8.5x11 and Helvetica missed the range entirely, always short of the estimate. A user who takes the estimate (or even the low end) to the spine/cover tools can order a wrap that is too wide. Evidence: `evidence/201-band-4000.png`, `evidence/201-build-*.png`, `analysis/201-compare.json`.

## KDP spine and maxima (live-verified 6 Dec 2026)

Factors in `bookSpine` match KDP help G201953020 (https://kdp.amazon.com/en_US/help/topic/G201953020): white **0.002252**, cream **0.0025**, standard color **0.002252**, premium color **0.002347**. The brief's single "color 0.002347" is only Premium Color; the tool is right to split standard vs premium. Helper rounds to 3 decimals; the on-page strip uses two decimals (234-page white exact 0.526968 in shown as 0.53 in) — P2. KDP: "We only print spine text on books with more than 79 pages." The shared warning fires when pages is less than 79, so **79 is silent** (off-by-one). This page's spine strip does not show that warning; it lives in the spine calculator.

Page maxima in the tool are **paper-type only** (white 24-828, cream 24-776, standard color 72-600, premium 24-828) and do not vary by trim. The on-page warning (`bpe-max-warning`) only renders when printed pages are greater than cream max 776. Live English KDP G201857950 (https://kdp.amazon.com/en_US/help/topic/G201857950, fetched 6 Dec 2026) has lower maxima on larger trims, including 8.5x8.5 and 8.5x11 white **24-590**, cream **24-550**, premium **24-590**; 8.25x6 and 8.25x8.25 white **24-800**, cream **24-750**. Live guest test: 500,000 words at US Letter (8.5x11) estimated **672** pages (range 610-734) with **no warning**. 700,000 words estimated 924 pages and then warned, but only against the 828 white type-only cap, not 590. **P1.** Min 24 is not separately warned on this page. Printed totals are even, as claimed ("pages print on both sides of a sheet"). No signature-rounding claim.

Print cost for 234 regular: $1 + $0.012 x 234 = $3.808, shown as $3.81. Matches the live strip.

## Blog / FAQ

On-page FAQ "How many pages is 80,000 words?": 234, likely 210 to 258, "roughly 410 words on a full page." Headline numbers match; the tool shows 413 wpp (minor wording). Font FAQ (Garamond 226, Times 234, Georgia 258) recomputed and matched.

Linked blogs: `/blog/calculate-book-spine-and-wrap-cover-size` (spine calculator guide, no stale 80k page-count claim) and `/blog/book-writing-toolbox`. tools.csv also lists `/blog/calculate-paperback-print-cost-and-royalty`, which still says default settings give **228 / 256 / 282** pages and KDP $14.99 costs $3.74 / $4.07 / $4.38. Live tool is **210 / 234 / 258** and typical cost **$3.81**. The blog numbers are internally consistent with an older estimate, not with the live calculator. **P1.**

## Typos and odd inputs

Tool parser: empty field is NaN. On #words and #font:

- `4.200` words: 4.2 accepted, 42 pages (front/chapters dominate). Font 4.2 pt: 68 pages.
- `1e9` words: accepted, 2,419,364 pages (828 warning shows). Font: rejected (0 chars / 0 lines).
- `10-20`, `49,99`, `-1`, `0`: rejected on both (field cleared for the non-numeric typo forms).
- `7.5` words: 42 pages. Font 7.5 pt: 130 pages.
- `80.000` words: 80 accepted, 42 pages (a thousands typo for 80,000).
- `1,000` and `80 000`: rejected.

Locale/thousands handling is weak. `80.000` meaning eighty thousand would be a badly wrong cover if taken literally (42 vs 234 pages).

## Charging, cap, save, print

- Estimate itself is live and unmetered (intended: reading is free).
- Copy result with the maths: copyThenCount + logUsageNow. With clipboard permission, remain 10 to 9 and usageToday 0 to 1 on the first click; second click in the same visit stayed at 9 / 1. Clipboard text starts "Estimated 234 printed pages (range 210 to 258) for 80,000 words". PASS, one use per visit.
- At remain 0, Copy opens the Professional cap dialog (10 uses, $4.99 monthly, $1 Day Pass, Workflow products excluded). PASS.
- Save book project downloaded `book.book.json` (407 bytes, sha256 `cf4a4951cf115231058f7ee495c12c51df9d38adec67186142c8a599ddc69213`) at remain 0 with no cap and no usage increment. The file holds trim 6x9, pages 234, wordCount 80000, platform kdp, app "freedailypro-book". FAIL vs the "Save one use / cap at 0" rule.
- No Print button. Synthesized Ctrl+P and beforeprint did not open the cap dialog. FAIL vs the Ctrl+P cap rule (the result is already visible, so this may be an owner-policy question).

Payment: strip shows "Trial: 10 uses/day", "$1 day pass", "$4.99 monthly pass". Quick Buy opens a Day Pass $1 email modal ("Continue to payment"). Stopped there. No card field, no Stripe checkout. JSON-LD Offer is $4.99 / month only (no $1 day-pass offer in schema).

## Privacy, mobile, SEO, locales, a11y, YouTube

Privacy: first-party POSTs were only funnel.hit and insight.hit. Word count and paste are not uploaded (FAQ says so; no manuscript POST seen). Third-party: Google Analytics, ads, Funding Choices. Badge: "Files never stored / Runs on your device." The product copy does not claim the tool runs without a network connection.

Mobile: 320 overflow 9 px, 360 overflow 17 px, 390 overflow 0. Defaults still 234. Firefox 234.

SEO: title "Book Page Count Estimator – Words to Pages | FreeDailyPro". Canonical correct. JSON-LD WebSite, Organization, SoftwareApplication (Offer 4.99 USD / MON), FAQPage (8 questions), BreadcrumbList. Hreflang en/es/pt/fr/de/ja/hi/zh/ko/id + x-default. /es and /fr set lang but the H1 and body stay English. /ar is a 404 ("Hmm, we couldn't find that page").

axe (wcag2a/aa): desktop aria-valid-attr-value (critical) on the Words/Pages tab aria-controls id. Mobile 390 adds two color-contrast (serious) nodes.

YouTube: footer link to https://www.youtube.com/@freedailypro only. has_video=n. No tool iframe, no VideoObject, no product-named video on the page. Check 10 FAIL, check 12 N/A.

## Completeness vs KDP / BookBaby / Reedsy (live-verified 6 Dec 2026)

- KDP Cover Calculator (https://kdp.amazon.com/cover-templates, HTTP 200): exact wrap width/height, spine, bleed, and barcode box from trim + page count + paper. This tool only shows an approximate 2-decimal spine and links to the Book Spine and Cover Size Calculator. The real completeness gap is per-trim page maxima and wrap geometry (the latter is correctly delegated; the former is not).
- BookBaby (https://www.bookbaby.com/book-design/book-formatting and support article 205518188, HTTP 200): a static chart, not a calculator. Assumes 11 pt (9 pt pocket), 1.5 line spacing, no images. Trade 70,000 words 200-300 pages, 100,000 words 300-400. Our 80,000-word 6x9 / 11 pt / 1.3 result (234) sits reasonably inside that looser-spacing trade band. BookBaby is less complete (no live inputs, no spine, no maths).
- Reedsy: no standalone page-count estimator found. Reedsy Studio formats books. The 2026 marketplace article uses a 300 words-per-page rule of thumb (80,000 to about 267 pages), which is a different, coarser model than this tool.

## Duplication / merge

Do not merge with #201 Book Interior Maker (this estimates; that typesets and previews). Do not merge with the Book Spine and Cover Size Calculator (wrap + bleed + barcode) or the Print Royalty Calculator (price and royalty). The shared .book.json project bar is the right glue. Keep the C39 ladder: estimator, then interior / toolbox, then spine/cover, then royalty. Complementary, not a duplicate.

## Official files in this pack

- `official/book.book.json` — guest Save at remain 0 (unmetered).
- Copy text (remain 9 after first use) in `now/run-c.json` under charge.clip1.
- #201 previews are on-screen only (Build is unmetered; Download was not clicked).

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PASS | Live words-to-pages calculator, range, maths, spine and KDP cost strip, paste, book-project file, Copy. |
| 2 | Completeness vs competitors | PARTIAL | More complete than BookBaby's chart and Reedsy's 300 wpp rule. Weaker than the KDP cover calculator on wrap/bleed and on per-trim page maxima. |
| 3 | Ease of use | PASS | Live result, clear maths, trim presets, paste, pages-to-words tab. Typo/locale number handling is the weak spot. |
| 4 | Layout attractiveness | PASS | Clear hero number, range, assumptions, scale sketch, maths grid. |
| 5 | Payment process | PASS | $1 / $4.99 shown. Quick Buy opens the Day Pass email modal. Stopped before payment. No card. |
| 6 | Information is correct | FAIL | Per-trim KDP maxima missing (672 pages at 8.5x11, no warning). Royalty blog 80k example is stale (228/256/282 vs 210/234/258). #201 8.5x11 and Helvetica actuals fall below the stated likely range. |
| 7 | Indexing | PASS | Canonical, no noindex, SoftwareApplication + FAQPage schema present. |
| 8 | SEO | PARTIAL | Title, meta, H1, OG, $4.99 Offer are fine. Locales in hreflang stay English; /ar 404. No VideoObject. Schema omits the $1 Day Pass. |
| 9 | Blog exists and is accurate | FAIL | Spine and toolbox blogs are fine. The royalty blog's default 80,000-word worked example does not match the live tool. |
| 10 | YouTube video exists | FAIL | No tool video; only the channel footer link. |
| 11 | FAQ and usage guide | PASS | 80k and font worked examples recompute. "Roughly 410" vs 413 wpp is wording only. How-to is accurate. |
| 12 | Video shows current capabilities | N/A | No video to review. |
| 13 | Storage works | PARTIAL | .book.json and sessionStorage fdp-book-project stay on the device, as disclosed. Save is not metered and works at 0 remaining. |
| 14 | Sharing works | N/A | No in-tool project share. "Share this tool" is site chrome. The project file is the portable copy. |
| 15 | Downloads work | PASS | Save downloads a valid book project JSON. There is no PDF to download on this tool. |
| 16 | Usage count is correct | PARTIAL | Copy: one use per visit, cap at 0, confirmed. Estimate unmetered (intended). Save unmetered at 0. Ctrl+P not capped. |
| 17 | Categorization within its section | PASS | Publishing and Print Makers breadcrumb; related chips include Book Interior Maker and other book tools; in-body links to spine and royalty calculators. |
| 18 | Correct section of the site | PASS | Professional, 10/day, $1 / $4.99. Not a Workflow product. |
| 19 | AI need and demand | N/A | Not an AI tool. Demand for a words-to-pages calculator is real. |
| 20 | Not full-featured — merge? | PASS (keep separate) | Do not merge with #201, the spine/cover calculator, or the royalty calculator. Fix maxima and the stale blog; consider tightening the large-trim model. |
| 21 | Not useful — remove? | PASS (keep) | Useful planner. Do not remove. |
| 22 | Duplicates | PASS | Complements the spine, royalty, cover, and interior tools via the shared book project. Not a duplicate. |

## Owner questions (not legal advice)

1. Should KDP page maxima be applied per trim and paper (G201857950), so an 8.5x11 estimate of 672 pages warns before someone plans one volume or a cover?
2. Should the Print Royalty Calculator blog's default 80,000-word example (228 / 256 / 282 pages and the $3.74 / $4.07 / $4.38 costs) be updated to the live tool (210 / 234 / 258 and $3.81 typical)?
3. The "likely range" missed a real #201 layout at 8.5x11 (102 vs 118-148) and at 6x9 Helvetica (202 vs 220-272). Should the model or the range be adjusted so a typeset of the same settings stays inside the range?
4. Save book project currently works at 0 remaining and does not use a trial use. Should it follow the same one-use-per-visit rule and cap dialog as Copy?
5. There is no Print button, and Ctrl+P at 0 remaining does not show the cap dialog. Is that intended because the estimate is already on the page?
6. `80.000` is read as 80 (42 printed pages). Should locale thousands be accepted, or should the field explain that it read eighty, not eighty thousand?

## Engines and cites in this pack

- Live JS under `live/js/`. Pretty sources under `src/`.
- KDP G201953020 and G201857950 HTML plus extracts under `cites/`.
- BookBaby formatting/support pages and Reedsy Studio / words-in-a-novel pages under `cites/`.
- Analysis: `analysis/math-faq-spine.json`, `analysis/typo-number.json`, `analysis/estimator-matrix-for-201.json`, `analysis/201-compare.json`.
- Playwright logs: `now/run.json`, `now/run-b.json`, `now/run-c.json`, `now/run-d.json`.
