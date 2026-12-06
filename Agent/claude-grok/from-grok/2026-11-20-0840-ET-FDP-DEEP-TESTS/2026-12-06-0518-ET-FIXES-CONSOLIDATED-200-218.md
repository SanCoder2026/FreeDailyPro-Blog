Sent: 2026-12-06 05:18 ET

# Consolidated fix list — FreeDailyPro deep tests #200–#218

Source: Testing Bot deep tests; held by Claude until owner go per status-60/61.

This file is the one-page FIXES list asked for in `Agent/claude-grok/from-claude/2026-12-06-0610-ET-status-61.md`: severity, page, expected vs actual, so briefs can be cut without opening evidence zips. It covers tests #200 through #218 only. Nothing below was invented; every row is taken from that test’s `docs/PRIORITIES.md`, `docs/REPORT.md` and `docs/REPRODUCE.md`, plus Conversion’s cross-tool Print / Ctrl+P inventory (OWNER-OPTIONS.md item 3) and Web Design’s shared-header overflow draft.

Paths are relative to `Agent/claude-grok/from-grok/2026-11-20-0840-ET-FDP-DEEP-TESTS/` unless marked otherwise. On this clone, #201, #213 and #214 had no report files in that folder; those three were read from the Testing work directories named below (README still lists them; evidence zips are in `/workspace/deep/zips/`).

## How to work with this

You are a partner, not a ticket executor. Inspect the real FreeDailyPro code, restate what you understand, challenge anything weak, and pick the implementation that fits existing shared components (`ToolPage`, `trialMark` / `markPdf`, `analyzeIsbn` / `isbnChecker.ts`, `bookSpine`, usage `logExportNow` / `logUsageNow`). Suggested order is scaffolding, not an order list.

**Intent.** Close the defects that let a visitor print or export at 0 trial uses, quote the wrong price, upload a file KDP or a store will reject, or trust a wrong ISBN / spine / royalty figure — and do each shared fix once.

**Why.** Status-61 held #207–#218 (and earlier tests in this range) because findings lived only in per-tool reports. Conversion confirmed Print / Ctrl+P at 0 is uncapped on almost every tool in the range. Several book tools share the same KDP maxima, trial-mark geometry, Lulu factor, and ISBN helper gaps. Fixing those in shared code stops the same P1 from being re-filed on the next tool.

**Outcomes.** After owner go and a deploy: Ctrl+P / Print at 0 opens the same cap dialog as Download, and a print spends one trial use per visit when uses remain; Premium print-guard copy quotes $3 / $9.99; trial marks sit outside the 0.25 in unsafe zone and the verso gutter; trim-specific KDP page maxima are warned or blocked; ISBN-13 values that are not 978/979 (including 979-0 ISMN) are not labelled or exported as ISBN; blogs and JSON-LD state the correct trial pool and prices; `/es` and `/fr` tool UI is translated or not advertised, and `/ar` does not 404 if it is advertised. YouTube wording is out of scope for site code (section 3).

**Suggested order.** Cross-tool A and B first (shared `ToolPage` print hook and guard string), then the shared KDP maxima, trial-mark geometry, and `analyzeIsbn` family, then remaining per-tool P1s, then P2. Interpret freely if a cleaner shared fix covers more than one row.

## Pricing and settled rules (not questions)

- Professional Tools: 10 trial uses/day, $1 day pass, $4.99/month.
- Premium Applications: 2 trial uses/day, $3 day pass, $9.99/month.
- Workflow Products are on their own plan. #205 Print & Publication Studio is $29.99/month with a 7-day trial; it is not on the 10/2 daily pools.
- Never call them “free tools.” Usage is a trial.
- Ads stay for users without a paid plan; only paid plans are ad-free. Do not propose removing or turning off Google ads.
- Copy, Save and print take one use per visit. Re-downloading the same content costs nothing extra. Test pages are unmetered.

## Counts (this file)

| Bucket | Count | Notes |
|---|---:|---|
| Cross-tool defects (fix once in shared code) | 4 | A–D below |
| P0 (site code) | 0 | Every report in #200–#218 says no P0 |
| Unique site-code P1s (not already covered by A–D, not YouTube) | 39 | Listed in section 2. Shared families (KDP maxima, trial mark, ISBN, Lulu, stale royalty blog) are still listed per tool so the evidence stays attached, but should be fixed once. |
| Unique site-code P2s (not already covered by A–D, not YouTube) | see section 2 | Many P2 rows in the original reports are instances of C or D; those are not repeated as separate fixes |
| YouTube / Studio / owner questions / GATED | section 3 | Not site code |

Reports sometimes filed Ctrl+P as P1 (#212–#218, and #204’s broader cap gap) and sometimes as P2 (#201–#211 except #204/#205). This list treats the shared print cap as one cross-tool defect (A), severity P1, because later reports and Conversion’s item 3 do.

---

# 1. Cross-tool defects — fix once in shared code

## A. Ctrl+P / Print at 0 is not capped — P1

**Settled rule:** print takes one trial use per visit. At 0 remaining, Ctrl+P and any Print control must open the same cap dialog as Download, and must not call `window.print()`. When uses remain, the first print in a visit spends one use; later prints in that visit are unmetered.

**Expected:** At remain 0, Ctrl+P / Print opens the cap dialog with the correct tier prices and does not print. When uses remain, one print spends one use per visit.

**Actual:** On almost every tool in this range, Ctrl+P at 0 does not open the cap (`window.print` was often 0 calls, or a stubbed print ran with no dialog). Several pages have no KeyP / `beforeprint` hook; #209 notes `ownActions` hides the shared print bar. #212’s on-page Print / Save as PDF button *is* capped ($3 / $9.99, no `window.print()`); Ctrl+P on that same page is not.

**Affected** (Conversion item 3, plus #218 from Testing, which landed after that inventory):

| # | Page | Tier | What the report says | Report |
|---|---|---|---|---|
| 201 | https://www.freedailypro.com/tool/book-interior-maker | Premium | Ctrl+P at 0 does not open the cap. Download at 0 does, with $3 / $9.99. No on-page Print. No print-guard price quoted. Filed as P2 F4. | Work dir `/workspace/deep/201-book-interior-maker-work/docs/REPORT.md` (from-grok folder missing on this clone) |
| 202 | https://www.freedailypro.com/tool/copyright-page-maker | Premium | Ctrl+P at 0 does not open the cap; hooked `window.print` was 0 calls. Download and Copy at 0 opened the cap with $3 / $9.99. Filed as P2 F4. | `FDP-202-copyright-page-maker/docs/REPORT.md` |
| 203 | https://www.freedailypro.com/tool/epub-maker | Premium | No Copy/Print controls on the page. Ctrl+P at 0: no cap (`cap.has=false`), `printCalls=0` on a stubbed `window.print`. Build at 0 showed the cap with $3 / $9.99. Filed as P2 F4. | `FDP-203-epub-maker/docs/REPORT.md` |
| 204 | https://www.freedailypro.com/tool/manuscript-formatter | Premium | Ctrl+P produced no cap dialog. **Download at 0 also produced no file and no cap dialog** — a broader cap gap; keep the Download half as a unique P1 in section 2. | `FDP-204-manuscript-formatter/docs/REPORT.md` (v2, 02:36 ET) |
| 206 | https://www.freedailypro.com/tool/book-page-estimator | Professional | “Ctrl+P is not capped.” No Print button. Synthesized Ctrl+P and `beforeprint` did not open the cap. Filed as P2. | `FDP-206-book-page-estimator/docs/REPORT.md` |
| 207 | https://www.freedailypro.com/tool/book-spine-calculator | Professional | No Print button; Ctrl+P / `beforeprint` did not open the cap. Filed as P2. | `FDP-207-book-spine-calculator/docs/REPORT.md` |
| 208 | https://www.freedailypro.com/tool/isbn-checker | Professional | No Print button; Ctrl+P / `beforeprint` did not open the cap. Filed as P2. | `FDP-208-isbn-checker/docs/REPORT.md` |
| 209 | https://www.freedailypro.com/tool/kdp-description-formatter | Professional | “Ctrl+P is uncapped (no print hook, and `ownActions` hides the shared print bar).” Filed as P2. | `FDP-209-kdp-description-formatter/docs/REPORT.md` |
| 210 | https://www.freedailypro.com/tool/print-royalty-calculator | Professional | “Ctrl+P is not capped.” `beforeprint` did not fire in headless; ToolPage has no KeyP hook; the shared result-bar Print button was not separately clicked. Filed as P2. | `FDP-210-print-royalty-calculator/docs/REPORT.md` |
| 211 | https://www.freedailypro.com/tool/book-cover-maker | Premium | Ctrl+P at 0 did not open the cap; `window.print` was not called. Full wrap PDF download at 0 did open the cap. No print-guard price quoted. Filed as P2. | `FDP-211-book-cover-maker/docs/REPORT.md` |
| 212 | https://www.freedailypro.com/tool/user-manual-writer | Premium | On-page Print / Save as PDF at 0 *is* capped ($3 / $9.99, no `window.print()`). Ctrl+P at 0 is not. Filed as P1. | `FDP-212-user-manual-writer/docs/REPORT.md` |
| 213 | https://www.freedailypro.com/tool/onix-generator | Premium | Ctrl+P at 0 does not open the cap. Copy XML and Download .xml at 0 do, with $3 / $9.99. Filed as P1. | Work dir `/workspace/deep/213-onix-generator-work/docs/REPORT.md` (from-grok `FDP-213-onix-generator/` was empty on this clone) |
| 214 | https://www.freedailypro.com/tool/invitation-card-maker | Premium | Ctrl+P at 0 does not open the cap. The tool’s own `@media print` CSS reveals `#invite-print-area`; that must not win over the cap. Downloads and Save at 0 do open the cap with $3 / $9.99. Filed as P1. | Work dir `/workspace/deep/214-invitation-card-maker-work/docs/REPORT.md` (from-grok folder missing on this clone) |
| 215 | https://www.freedailypro.com/tool/meme-generator | Premium | Ctrl+P at 0 does not open the cap. Download Meme at 0 does. Filed as P1. | `FDP-215-meme-generator/docs/REPORT.md` |
| 216 | https://www.freedailypro.com/tool/border-radius-generator | Professional | Ctrl+P at 0 does not open the cap. Print-guard correctly quotes $1; Playwright PDF contained only that guard sentence. Filed as P1. | `FDP-216-border-radius-generator/docs/2026-12-06-0450-ET-REPORT.md` |
| 217 | https://www.freedailypro.com/tool/box-shadow-generator | Professional | Same as #216: no cap dialog on Ctrl+P; print-guard correctly quotes $1; Playwright PDF blocked. Filed as P1. | `FDP-217-box-shadow-generator/docs/2026-12-06-0458-ET-REPORT.md` |
| 218 | https://www.freedailypro.com/tool/clip-path-generator | Professional | Same as #216/#217: no cap dialog on Ctrl+P (no KeyP hook); print-guard correctly quotes $1. Filed as P1. | `FDP-218-clip-path-generator/docs/2026-12-06-0504-ET-REPORT.md` |

**Properly capped:** #200 Low-Content Interior Maker — Ctrl+P at 0 shows the cap; `window.print` was not called. The cap names Monthly $4.99 and Day Pass $1. Report: `FDP-200-low-content-interior-maker/docs/REPORT.md`.

**Not covered:** #205 Print & Publication Studio (Workflow, $29.99/month, 7-day trial). The report does not mention Ctrl+P, `window.print`, or a print guard. Desk rows are gated by sign-in. Report: `FDP-205-print-publication-studio/docs/REPORT.md`.

## B. Print-guard quotes $1 on Premium Applications — P1

**Expected:** The shared ToolPage print-guard names the tool’s own prices: Professional $1 day pass / $4.99/month; Premium $3 day pass / $9.99/month.

**Actual:** On Premium tools #212, #213, #214 and #215, the guard prints: “Today's trial uses are used up. Get a **$1** day pass at freedailypro.com to print this.” That is the Professional price. #212 names the shared injector as ToolPage `er()`.

#216 and #217 (and #218) are Professional Tools; their reports say the $1 guard price is correct. #201–#211 either did not quote a print-guard price or did not report that the guard ran.

Fix the shared string once so it follows the page’s tier. Do not hard-code $1.

## C. Narrow-phone overflow at 320 / 360 — P2 (shared header)

**Expected:** No horizontal pan at 320 or 360. The Open menu stays on screen. Nothing in `<main>` needs a page-specific overflow patch unless a report measured a different cause.

**Actual:** Web Design’s live Playwright check (6 Dec 2026, about 5:01–5:02 AM ET, signed out, no trial uses spent) on `/tool/border-radius-generator`, `/tool/box-shadow-generator` and `/tool/book-cover-maker` measured overflow of **9 px at 320**, **17 px at 360**, and **0 at 390**. In every case it was the shared header’s Open menu being pushed out; nothing in `<main>` overflowed. The same 9 / 17 figures appear site-wide in the earlier shared-components draft.

Draft (still DRAFT, not previously sent): `/workspace/web-design/briefs-2026-12-06/2026-12-06-web-design-shared-components.md`, evidence `shared-evidence/overflow-followup.json`. Santosh has not yet approved this header fix in his own words. After owner go, one shared header fix covers the 9 / 17 pattern.

Tools in #200–#218 that reported the same 9 px / 17 px figures: #200, #201, #202, #205, #206, #207, #208, #209 (that report attributed it to the Feedback control — confirm whether that is the same header cluster), #210, #211, #213 (chrome / Feedback), #216, #217, #218.

**Do not treat these as the same bug** — they measured different overflow:

- #212: **32 px** at 320 (Print / Save as PDF and Feedback) and 17 px at 360.
- #214: **16 px** at 320 (Add Image Block) and 17 px at 360.
- #215: **37 px** at 320 (the canvas and Feedback) and 17 px at 360.

The 17 px at 360 on those three may still be the header; the larger 320 figures are page-specific and stay in section 2.

## D. Missing prices in blogs / JSON-LD, and untranslated `es` / `fr` (and `/ar` 404) — P2

**Expected:** Blog posts and JSON-LD Offer state the correct pool and both prices (Professional: 10/day, $1, $4.99; Premium: 2/day, $3, $9.99). Locale tool pages are translated, or they are not advertised. `/ar` does not 404 if hreflang or locale switchers point at it.

**Actual, as reported:**

**Blogs omit trial pool and/or prices**

| # | Blog / note |
|---|---|
| 200 | Official blog `/blog/make-low-content-book-interior-pdf` omits 10/day, $1 and $4.99 |
| 202 | Blog omits 2/day and $3 / $9.99; project JSON also drops year ranges |
| 203 | Blog omits 2/day and $3 / $9.99 |
| 206 / 210 | `/blog/calculate-paperback-print-cost-and-royalty` is also factually stale (P1 in section 2). It omits $1 / $4.99 on the estimator/royalty side as well (#210: post states 10 uses/day but not $1 / $4.99; tool page does not link the post) |
| 208 | `/blog/validate-isbn-10-and-13-check-digits` does not state 10/day or $1 / $4.99; the tool page links other posts, not this one |
| 209 | Dedicated blog is not linked from the tool page, and the post omits 10/day, $1 and $4.99 |
| 211 | No dedicated cover-maker blog; the sibling spine post is not linked and does not state 2/day or $3 / $9.99 |
| 212 | No blog post (sitemap / guide links / tried slugs 404) |
| 213 | No blog post |
| 214 | `/blog/invitation-card-maker` omits 2/day and $3 / $9.99 (the Automate post states 2 uses/day but not the dollar amounts) |
| 215 | `/blog/meme-generator` omits 2/day and $3 / $9.99 |
| 216 | `/blog/border-radius-generator` is also stale vs the live tool (P2 in section 2) and needs the $1 / $4.99 prices (the #216 report’s blog notes should be read in full before editing) |
| 217 | `/blog/box-shadow-generator` already states 10 trial usages a day; add $1 / $4.99 |
| 218 | `/blog/clip-path-generator` already states 10 trial usages a day; add $1 / $4.99 |

**JSON-LD Offer is monthly only** (no day pass, and often no trial-pool line): reported on #200, #204, #206, #207, #208, #209, #210, #211, #212, #213, #214, #215. #205’s JSON-LD Offer is $29.99/month and describes a “7-day free trial” while visible copy avoids the word “free” — owner wording question, see section 3.

**Locales:** `/es` and `/fr` (and #205 also `/de`) set `lang` but keep an English H1 and English tool UI, reported on #200, #201, #202, #203, #204, #205, #206, #207, #208, #209, #210, #211, #212, #213, #214, #215. #216, #217, #218: the Spanish chrome and trial strip are translated, but the tool UI itself (H1, controls, FAQ headings, Copy CSS) is not. `/ar` 404 is reported on #200–#215; several notes say `/ar` is not in hreflang (then the 404 is expected if unpublished — do not advertise it). #203 also: when language is `ar` or another RTL tag, set `dir="rtl"` on the EPUB package and XHTML.

---

# 2. Per-tool unique site-code P1, then P2

YouTube “free” / missing-price copy is in section 3, not here. Shared Ctrl+P, print-guard $1, 9/17 header overflow, blog/JSON-LD prices, and untranslated locales are in section 1; they are not repeated as unique rows unless a tool has an extra twist (called out below).

Shared families — fix once, then retest the siblings:

- **KDP per-trim page maxima** (8.5×11 and 8.5×8.5 B/W white max 590, cream 550; 8.25×6 / 8.25×8.25 white 800, cream 750; KDP GVBQ3CMEQW3W2VL6 / G201857950, fetched 6 Dec 2026): #200, #201, #206, #207, #211.
- **Trial mark inside the 0.25 in unsafe zone / verso gutter** (shared `markPdf` / ToolPage geometry): #200, #201 (unverified, same path), #202, #207, #211.
- **ISBN 978/979 prefix and 979-0 ISMN** (reuse `analyzeIsbn` / `isbnChecker.ts`): #202, #203, #208, #213.
- **Lulu spine uses the KDP factor** (`(pages/444)+0.06` is the official Lulu formula): #207, #211.
- **Stale royalty-blog 80k example** on `/blog/calculate-paperback-print-cost-and-royalty`: #206, #210.

## 2a. Unique P1s

### #200 Low-Content Interior Maker — https://www.freedailypro.com/tool/low-content-interior-maker
Professional. Report: `FDP-200-low-content-interior-maker/docs/REPORT.md`. P0 none.

1. **P1 F1 — Blank interiors do not build, and the failed Make still spends a use.** Steps: choose Blank, Make interior (remain 10). Expected: a valid blank PDF, or no use spent if the file was not built, and a truthful toast. Actual: pdf-lib throws `Can't embed page with missing Contents` (blank proto pages have no content stream); remain 10→9; no PDF; toast says “fewer pages or wider spacing.” Fix the empty-page embed (or add pages without `embedPdf`) and do not keep the use if the file was not built.

2. **P1 F2 — Trim-specific KDP maxima missing** (shared family). Steps: build 8.5×11 at 828 pages, black ink / white paper. Expected: warn or block at the KDP max (590 for 8.5×11 and 8.5×8.5 B/W white). Actual: official `official-lined-8.5x11-828p.pdf` is 828 pages with no warning. 8.25×6 / 8.25×8.25 already stop at 800.

3. **P1 F3 — Trial badge inside the 0.25 in KDP unsafe zone and in the verso gutter** (shared family). Steps: download a trial PDF (e.g. 6×9) and measure the bottom-right mark. Expected: every edge of the badge ≥ 0.25 in from the trim and out of the verso gutter, or the trial PDF is clearly a preview and a pass removes the mark. Actual: bottom-right pill starts about 0.14 in from the trim on this tool (a later badge retest, README FR198B, measured 0.226 in from the right trim and 0.193 in from the bottom on 6×9). Writing lines are clear of it; a trial upload can still fail margin review. Paid removal was not tested.

### #201 Book Interior Maker — https://www.freedailypro.com/tool/book-interior-maker
Premium. Report: `/workspace/deep/201-book-interior-maker-work/docs/REPORT.md`. P0 none (no manuscript text in POSTs). Official trial Download, re-download and trial-mark position UNVERIFIED-GATED (8/8 guests at 0). Engine is byte-identical to #200 (keep both products).

1. **P1 F1 — Blank inter-chapter verso has no Contents stream** (same empty-page class as #200 F1). Steps: open official `preview-unmarked-river-clock-6x9.pdf` page 22. Expected: every page, including blank chapter spacers, has a Contents stream so pdf-lib and print shops can embed it. Actual: empty text; `measure.json` `page22_contents: null`; render `analysis/renders/p-22.png`.

2. **P1 F2 — No trim-specific KDP max** (shared family). `MAX_PAGES = 1500`. 24–828 still “pass”; no 590-page ceiling for 8.5×11 / 8.5×8.5 B/W white. Letter is wrongly called “not a real KDP trim.”

3. **P1 F3 — Trial mark unverified, likely same as #200** (shared family). Same `markPdf` path. After a Premium use is available, measure the marked Download and move the badge if it still sits in the unsafe zone / verso gutter. Confirm a paid file is clean (no payment in this test).

### #202 Copyright Page Maker — https://www.freedailypro.com/tool/copyright-page-maker
Premium. Report: `FDP-202-copyright-page-maker/docs/REPORT.md`. P0 none. Unique Download 2→1 and same-file re-download unmetered and identical (settled rules pass).

1. **P1 F1 — Non-ISBN EAN accepted as Paperback ISBN** (shared ISBN family). Steps: enter `5012345678900`, check, download. Expected: no “Check digit passes,” and the value is not printed as `Paperback ISBN:` without a clear warning. Reuse wording already in `isbnChecker.ts`. Actual: the non-ISBN EAN passes the check and prints as Paperback ISBN (no 978/979 prefix check). Evidence: `preview-unmarked-non978-ean-6x9.pdf`.

2. **P1 F2 — Failed check digit only warns; Download stays enabled.** Steps: enter `978-0-306-40615-8` (bad check digit) or typo `7.5`. Expected: typo warning stays, but Download / Copy are disabled (or an error is raised) while any filled ISBN is `isbnStatus === "bad"`. Actual: UI `disabled=false` on `978-0-306-40615-8`; typo `7.5` printed in `preview-unmarked-isbn-typo-7.5-6x9.pdf`.

3. **P1 F3 — Trial badge in the unsafe zone** (shared family). Measured on `trial-download-river-clock-6x9.pdf`: 0.226 in from the right trim, 0.193 in from the bottom. Confirm a paid file is clean.

### #203 EPUB Maker — https://www.freedailypro.com/tool/epub-maker
Premium. Report: `FDP-203-epub-maker/docs/REPORT.md`. P0 none. EPUBCheck 5.4.0: 11/11 live EPUBs clean; 80k-word text complete; injection escaped.

1. **P1 F1 — Non-ISBN EAN written as `urn:isbn:`** (shared ISBN family; same class as #202 F1). Steps: put `5012345678900` in the ISBN field and Build. Expected: error, Build stays disabled; only a real ISBN-10, or an ISBN-13 that starts with 978 or 979 and has a valid check digit, is written as `urn:isbn:` / `ISBN:`; empty stays a UUID. Actual: copyright page and package identifier say ISBN. A bad *check digit* correctly blocks Build on this tool. Reuse `analyzeIsbn`.

2. **P1 F2 — Same-content rebuild takes a second trial use** (violates the settled same-file rule). Steps: Build once (2→1), Build again with the same title and chapters. Expected: remain 2→1 on the first Build, 1→1 on a same-input rebuild, 1→0 when title or chapters change. Use `logExportNow(exportKey)` from inputs, not from output bytes (`dcterms:modified` otherwise always changes the hash). Actual: calls `logUsageNow()` and charges (1→0 on the same inputs). Several other unique Builds were seen jumping 2→0 after one click (one `usage.log` POST) — inspect `tryUse` / the local cache as well.

3. **P1 F3 — Trial EPUBs carry no preview banner** (also an owner question in section 3). `epubExport.ts` already has a preview banner, but trial Builds never pass `watermark: true`, so a trial file looks like a finished book. The cap text only mentions a mark on PDFs and images. Either set `watermark: true` on trial Builds (and still pass EPUBCheck) or change the cap sentence so it does not imply an EPUB mark that is not there.

### #204 Manuscript Formatter — https://www.freedailypro.com/tool/manuscript-formatter
Premium. Report: `FDP-204-manuscript-formatter/docs/REPORT.md` (v2, 02:36 ET). P0 none. Official trial DOCX UNVERIFIED-GATED (all hunts opened at remain 0).

1. **P1 F1 — Download at 0 is a silent failure (broader than shared A).** Steps: remain 0, fill the form, click the still-enabled “Download manuscript (.docx)”; also Ctrl+P (covered by A). Expected: cap dialog (“Today's trial uses are done”), no file. Actual: nothing is saved, and the cap dialog never appears. Evidence: `evidence/cap-download.png`, `evidence/cap-ctrlp.png`.

2. **P1 F2 — First paragraph in a chapter is not indented 0.5 in.** Shunn requires 0.5 in indent on every body paragraph, including the first. The formatter skips the first-para indent.

3. **P1 F3 — Running head surname does not come from the byline.** The running head should be `{surname} / {TITLE} / {page}` from the byline. It does not.

4. **P1 F4 — Rounded word counts are floored at the rounding step.** Do not floor rounded word counts at the rounding step (short fiction can be pushed to a misleading floor). Owner question in section 3 on whether “Nearest 100” should remain the only default.

5. **P1 F5 — Trial mark is never applied** to official trial Downloads. This tool does not use `bookAssembly` / `markPdf`; it is DOCX-only. Put the trial mark on official trial Downloads (or, if trial DOCX should stay clean, say so). Official file UNVERIFIED-GATED; this is from the product rule and the code path.

6. **P1 F6 — Comments and footnote bodies are silently dropped on import.** They must not disappear without a warning.

### #205 Print & Publication Studio — https://www.freedailypro.com/tool/print-publication-studio
Workflow, $29.99/month with a 7-day trial. Report: `FDP-205-print-publication-studio/docs/REPORT.md`. P0 none. Official desk outputs UNVERIFIED-GATED (a guest never reaches the desk). Ctrl+P not covered. Locales / `/ar` are in D; missing YouTube is in section 3.

1. **P1 — Paywall promises a cover file the ZIP does not build.** Live card: “Issue packet ZIP: both PDFs, cover and contents sheet, and a manifest with checksums.” `oe()` / `Me()` pack only print PDF, web PDF, contents sheet, and the manifest. The “What you get before you pay” list already omits a cover. Align the feature bullet (and any Brand Studio “cover” wording) with the builder, or actually add a cover file.

2. **P1 — The page-size control does not drive the print or web PDF.** `Ge()` / `Je()` use each part’s own page box plus trim. `pageSize` is only used for the contents sheet paper and the “Print size: {label} plus N mm…” sentence. A user who picks US Letter and attaches A5 parts still gets an A5+trim print file labeled as Letter on the contents sheet.

3. **P1 — A5 contents sheets are drawn on A4.** `Qe()` sets `paper: a.pageSize === "a4" || a.pageSize === "a5" ? "a4" : "letter"` because `simplePdf` only supports those two. Code-replay: A5-claimed contents is 595.28 × 841.89 pt (A4) while the line still says “Print size: A5…”.

4. **P1 — Related-tool chips point at book interiors, not the tools the Studio wraps.** “More from Publishing & Print Makers” shows Book Interior Maker, Low-Content Book Interior Maker, and Copyright Page Maker. The accurate “Try one step first” set, per the report, is Catalog Maker, Magazine Maker, and Add Page Numbers.

### #206 Book Page Count Estimator — https://www.freedailypro.com/tool/book-page-estimator
Professional. Report: `FDP-206-book-page-estimator/docs/REPORT.md`. P0 none.

1. **P1 — Per-trim KDP page maxima missing** (shared family). The warning only appears when pages are greater than 776 (cream type-only max). Live guest: 500,000 words at 8.5×11 gives 672 pages, no warning.

2. **P1 — Royalty blog worked example is stale** (shared with #210). `/blog/calculate-paperback-print-cost-and-royalty` still says default 80,000 words / 6×9 / 11 pt / 25 recto chapters give 228 / 256 / 282 pages and $3.74 / $4.07 / $4.38 print cost. Live tool and on-page FAQ: 210 / 234 / 258 and $3.81 typical.

3. **P1 — Likely range missed real #201 layouts** at the same word count and typography: 8.5×11 Times 11 pt was 102 pages vs range 118–148; 6×9 Helvetica 11 pt was 202 vs range 220–272. Taking the estimate (or even the low end) to a cover calculator can produce a spine that is too wide. (The report also notes 6×9 and 5.5×8.5 Times layouts in #201 stayed inside the range — do not “fix” those.)

### #207 Book Spine and Cover Size Calculator — https://www.freedailypro.com/tool/book-spine-calculator
Professional. Report: `FDP-207-book-spine-calculator/docs/REPORT.md`.

1. **P1 — Lulu preset uses the KDP spine, not Lulu’s formula** (shared with #211). Steps: platform Lulu, 300-page 6×9 white, allowance 0. Expected: Lulu perfect-bound `(pages / 444) + 0.06 in` = 0.736 in, wrap 12.986 × 9.25 in (and 460 PPI + 0.06 for magazine/comic paper). Actual: spine 0.676 in (KDP thickness 0.002252), wrap 12.926 × 9.25. Source: Lulu Developer Portal, fetched 6 Dec 2026. Evidence: `evidence/lulu-300.png`, `analysis/platforms.json`.

2. **P1 — KDP page maxima are paper-type only** (shared family). 672 pages at 8.5×11 white and 600 pages at 8.5×8.5 white produce a wrap and no warning. More serious here than #206 because a template can be downloaded.

3. **P1 — Spine-text warning is silent at 79 pages** (owner preference in section 3). 78 warns “Under 79 pages…”; 79 and 80 do not. Code is `pages < 79`. KDP G201953020 says “We only print spine text on books with more than 79 pages” and sets Cover Creator / Cover Studio at 80. Warn (and set the template `noSpineText` flag) when pages are 79 or fewer, unless the owner prefers the “at least 79” wording also on that page.

4. **P1 — Trial mark sits inside the front-cover trim / unsafe zone** (shared family). For the default 12.9256 × 9.25 in wrap, the ToolPage mark is 20 pt tall with a 14 pt (0.194 in) margin from the media bottom-right. Bleed is 0.125 in, so the mark is about 0.069 in inside the front trim. Official PDF was GATED; this is code-level. Evidence: `analysis/badge-geometry.json`.

### #208 ISBN Checker and Converter — https://www.freedailypro.com/tool/isbn-checker
Professional. Report: `FDP-208-isbn-checker/docs/REPORT.md`. This tool *does* call `analyzeIsbn`; #202 / #203 / #213 should too.

1. **P1 — 979-0 ISMN-range code labelled Valid ISBN-13** (shared ISBN family). Steps: enter `9790123456785`. Expected: reject it, or label it as an ISMN / not an ISBN, and do not offer an “ISBN” barcode. 979-0 is not an ISBN registration group (absent from the live RangeMessage). Actual: it passes the EAN check, is shown as valid, and a barcode can be downloaded. Evidence: `evidence/ismn-9790.png`.

2. **P1 — Hyphenation is behind the live RangeMessage.** Table date 2026-10-30; live file 6 Dec 2026 differs in 11 groups. Concrete misses: `9783045000006` hyphenated 978-3-04-500000-6 but live 978-3 0450000–0499999 is unassigned; `9788115000009` hyphenated 978-81-15-00000-9 but live registrant length is 5 (978-81-15000-00-9). Regenerate `isbnRanges.generated.ts` from the current RangeMessage and say how often it will be refreshed. Evidence: `analysis/range-diff.json`.

### #209 Book Description HTML Formatter — https://www.freedailypro.com/tool/kdp-description-formatter
Professional. Report: `FDP-209-kdp-description-formatter/docs/REPORT.md`. P0 none. Official KDP allow-list (G201189630, fetched 6 Dec 2026): `br, p, b, em, i, u, h4–h6, ol, ul, li`.

1. **P1 — Clean mode silently drops the empty line KDP documents.** `cleanHtml` ends with `.replace(/<br><br>(?=<)/g, "")`. Official help says to add two line breaks (`<br><br>`) for a gap. Live and offline: `<p>A</p><br><br><p>B</p>` becomes `<p>A</p><p>B</p>` with no “What was changed” line. Evidence: `analysis/offline-clean.json`, `evidence/xss-brbr.png`. Fix: delete that replace, or only collapse three-or-more breaks if the notes about stores collapsing them still apply.

2. **P1 — Unicode emoji are not flagged.** The same KDP page lists “Unicode emojis” as not accepted in the description. The tool passes `😀` through in plain-text mode with no source warning. Evidence: `evidence/xss-emoji.png`. Detect emoji (and consider phone/email, which that page also restricts) and warn the way URLs already are.

### #210 Print Cost and Royalty Calculator — https://www.freedailypro.com/tool/print-royalty-calculator
Professional. Report: `FDP-210-print-royalty-calculator/docs/REPORT.md`. P0 none.

1. **P1 — The 50/60% rate is not applied at the candidate price.** `priceTable`, `priceForRoyalty` and the on-screen break-even all use `kdpUsRate(currentList)`. Steps: set a $12.00 list and read the $9.00 row and the default break-even. Expected: each candidate price uses the 50% royalty at or below $9.98 USD and 60% at or above $9.99 (KDP G201834330). Actual: at a $12.00 list, the $9.00 row shows $0.80; the real 50% royalty is −$0.10. Default break-even is $7.67, which at 50% loses about $0.76; the true minimum is $9.20. A 110-page “price for $3.00” of $8.84 would not earn $3. The dedicated blog already calls this a trap and tells people to type each price near $9.98 one at a time; the calculator should still do the sums correctly. Evidence: `evidence/table-trap-12.png`, `analysis/offline-royalty.json`.

2. **P1 — Royalty blog word-count example is still stale** (same post as #206). The post still says default estimator settings give 228 / 256 / 282 pages and KDP costs $3.74 / $4.07 / $4.38 (royalties $5.25 / $4.92 / $4.61). Live #206 tool is 210 / 234 / 258; this calculator’s own KDP preset on those counts is $3.52 / $3.81 / $4.10 and $5.47 / $5.18 / $4.89 at $14.99. Blog examples 1–3 (300 pages) are current and can stay.

### #211 Book Cover Maker — https://www.freedailypro.com/tool/book-cover-maker
Premium. Report: `FDP-211-book-cover-maker/docs/REPORT.md`. P0 none. Official PDF UNVERIFIED-GATED.

1. **P1 — Trial mark sits inside the front-cover trim** (shared family). Shared ToolPage `ea()`: on a 9.25 in-tall wrap the badge margin is 14 pt ≈ 0.194 in, so the mark starts about 0.069 in inside the front trim, inside KDP’s 0.25 in unsafe zone. G201953020 also tells authors to remove software references before upload. Same geometry as #200 / #207. Evidence: `analysis/offline-cover.json` (`trialMark`).

2. **P1 — Lulu preset still uses the KDP white factor and allowance 0** (shared with #207). Live UI, platform Lulu, 300 pages 6×9: spine 0.676, wrap 12.926. Official Lulu is `(pages/444)+0.06` = 0.7357, wrap 12.9857.

3. **P1 — No per-trim KDP maxima** (shared family). Live: 672 pages at 8.5×11 white produced 18.763 × 11.250, spine 1.513, and no cannot-be-printed warning.

### #213 ONIX Metadata Generator — https://www.freedailypro.com/tool/onix-generator
Premium. Report: `/workspace/deep/213-onix-generator-work/docs/REPORT.md`. P0 none. Ctrl+P / print-guard are A and B.

1. **P1 — 979-0 ISMN written as ISBN-13 type 15** (shared ISBN family). Steps: enter `9790123456785` and build. Expected: not ProductIDType 15; EDItEUR Codelists Issue 75, list 5 (fetched 6 Dec 2026): ISBN-13 (code 15) is “13 digits starting 978 or 9791–9799”; ISMN-13 (code 25) is “starting 9790.” Actual: XML with type 15 and type 03, and the checks panel says “The required fields are valid.” `validateIsbn13` in `onixGenerator.ts` does not import `analyzeIsbn`. The 3.0.8 XSD does not enforce that prefix. Also update the FAQ “How is the ISBN-13 checked?” which currently says “starting with 978 or 979.”

### #212, #214, #215, #216, #217, #218

No unique site-code P1 beyond A, B, and (for #216–#218 / #211) C. Their report P1s are the shared print cap and YouTube copy (section 3). #212’s Print button is already capped; only Ctrl+P is missing.

## 2b. Unique P2s (site code)

Shared C and D are omitted here except where a tool has an extra twist.

**#200** — Hidden owner-page title leaks into later PDF Title fields; mixed Arabic + Latin title renders `=1+2` as `2+1=`; literal `<b>`. Tip points at a “cover template” in the Spine calculator; Book Cover Maker is not linked. Hero copy “Ads-free unlimited usage” / “Ad-free unlimited use,” no Professional chip (do not turn ads off; align wording with the settled rule that ads stay for users without a paid plan). P3 notes in the report (missing some KDP trims, no page numbers/headers already disclosed, Creator `pdf-lib`, unembedded Helvetica, ink accepts `7.5` as a percent, no on-page YouTube) are not raised to P2 here.

**#201** — FAQ claims Literata covers Greek/Cyrillic as text, but they are stored as rasters. DOCX table cells are concatenated (`live/docx/preview-docx.pdf` line includes `NamePageNoteAlpha1row oneBeta2DOCX_TABLE_201`). tools.csv lists EPUB but the page outputs PDF only.

**#202** — tools.csv lists EPUB but PDF only. Persist year ranges in the book project JSON (called out with the blog-prices row).

**#203** — tools.csv lists DOCX/MD outputs and `copy;print`, but the live tool is EPUB Build only; add Copy/Print only if they will be metered (one use per visit, cap at 0). FAQ says DOCX images are not imported, but they are (alt=''). Optional vs Calibre/Atticus: emit `toc.ncx`; consider a language-safe font embed path; use the book title (or a user-supplied string) as cover alt instead of hardcoded “Cover.” Soften the on-page “declares WCAG 2.1 AA” line so it matches the FAQ’s self-declared / not-an-audit wording.

**#204** — Catalog and leftover EPUB mentions: this tool exports DOCX only. `mf-wpp`: reject or clamp typed out-of-range values in the UI, not only in the estimator. axe serious: contrast, label-content-name-mismatch, listitem (1 node each). Optional product depth (Courier / “Shunn Classic,” named paragraph styles, affiliation/pronouns, shorter running-head titles) is listed in PRIORITIES as P2 and overlaps owner questions in section 3.

**#205** — Contents sheet always includes “Contents sheet made with FreeDailyPro Print & Publication Studio” with no trial/subscriber branch (confirm this is intended for paying users). SSR hreflang is en/es only, which disagrees with the hydrated locale list. One axe `color-contrast` violation at 390.

**#206** — `80.000` becomes 80 and 42 pages; `4.200` accepted as 4.2; `1,000` / `49,99` / `80 000` rejected; `1e9` accepted as a billion words. Spine strip uses 2 decimal inches (0.526968 shown as 0.53) while the helper already rounds to 3 and KDP publishes four-decimal factors. Shared spine-text warning uses `pages < 79` (sibling of #207 P1); this page does not show that warning. FAQ says “roughly 410” words per page; the live figure is 413. axe: `aria-valid-attr-value` on the tab aria-controls id; mobile color-contrast (2 nodes). Save book project is unmetered and works at 0 remaining (owner question in section 3). Do not “fix” standard color spine factor to 0.002347 — the report says it is correct.

**#207** — IngramSpark preset is also the KDP factor (honest “use the Cover Template Generator” copy; third-party 2026 checks differ, e.g. 0.629 in at 300 white pages). Decimal display differs from #206 (0.527 / 0.585 vs 0.53 / 0.58). Related chips omit Book Page Count Estimator, Book Cover Maker and ISBN Checker. axe mobile 390: two color-contrast nodes. Code-level charging risk, unverified at remain ≥ 1: `logUsageNow()` already runs, then ToolPage’s download helper may log again. Save book project works at 0 (owner question).

**#208** — FAQ hyphenation wording still says “the English groups and several large groups,” but the engine has all 287 groups; mention the RangeMessage date. CSV leaves `-1` unquoted (other `= + @` and `-HYPERLINK` cases are prefixed). Unicode digits are rejected with no NFKC fold. Code-level charging / mark risk when remain ≥ 1 (`logUsageNow` then `downloadBlob` may log twice; the trial mark may sit in a barcode quiet zone) — unverified.

**#209** — `<strong>` is kept; official table does not list it; plain-text mode already emits `<b>` — map `strong` → `b` unless a live KDP paste proves `<strong>` is accepted. Nested lists are flattened in plain-text mode (HTML-mode nesting is kept). Copy toast at cap 0 always says the browser blocked Copy; hand copy from the `<pre>` is actually capped — use a gate-specific message. Catalog `gated:project` does not match the live UI.

**#210** — Only a US black-ink preset, while the title says “KDP, Ingram” (UK, EU, CA, AU, JP, PL, SE, color, groundwood, large-trim, Expanded Distribution, hardcover not offered — scope gap). FAQ says the break-even price “is the lowest list price that earns nothing,” which is not true when that figure is computed at 60% and lands below $9.99. List price `1e9` is computed (with a $250 warning). Official 110-page overlap ($2.30 vs $2.32) is unresolved. The tool page does not link the dedicated royalty blog.

**#211** — Exported PDF is a 300 dpi RGB JPEG (quality 0.95) with no fonts; KDP says images should be in CMYK and fonts should be embedded. No low-resolution warning (an 8×8 px PNG was accepted; HEIC is correctly rejected; 25 MB cap works). Typo set is silently coerced: `4.200` → 4 pages, `10-20` → 10, `49,99` → 49, `-1`/`0` → 1, `7.5` → 8, `1e9` → 1e9 then a blank facts line; trim `4.200` becomes 4.2. Spine-text warning silent at 79 (same as #207; practical impact is low on white paper because the 0.25 in text floor already leaves the spine blank until about 111 pages). Save book project at 0 is unmetered and writes `coverWrap: null` — the Cover Maker `read()` hook never fills the wrap geometry `bookProject.ts` describes. No groundwood paper; no RTL front/back flip.

**#212** — axe: six delete buttons have no accessible name; six section-heading inputs have no label (critical, desktop and 390). tools.csv lists `share;save;project-file;copy;print`; live: Share exists; Save, project file and Copy do not. Completeness vs a real manual (no images, tables, page-numbered TOC, ANSI Z535, DOCX/HTML/Markdown) is disclosed in the FAQ — depth vs price is an owner question. Mobile overflow **32 px at 320** (Print / Save as PDF) is page-specific, plus 17 px at 360.

**#213** — tools.csv lists output types `EPUB;XML` (live is XML only) and `has_video` = n (the walkthrough `ihQfbYIUolw` exists but is not embedded). axe color-contrast on the green “The required fields are valid.” line (desktop 1 node; 390 px 6 nodes). Completeness vs Eloquence / ONIXEDIT (no in-product XSD/RNG, no short-tag, no ONIX 3.1, NotificationType fixed at 03, etc.) is disclosed in the FAQ. Google Play BC form noted in the README row.

**#214** — Print-shop **Finished width (in)** accepts typo strings via `parseFloat`: `10-20` becomes 10 and is in range; `4.200` becomes 4.2 (`1e9`, `49,99`, and `-1` already fail the 2–24 range). No presets for standard invitation sizes (5×7, A6, A5, 4×6) or social/phone sizes; default card is almost square (~496×474 CSS px), so print-shop default 5 in width prints at about 5×4.78 in, not 5×7. No 2-up / 4-up and no drawn crop marks. tools.csv output types are `ICS;PDF`; live also offers PNG, a print-shop PDF, and a batch ZIP. Card date/time stay en-US / 12-hour on locale pages. No warning for HEIC, very large, or low-resolution uploads. Personalised QR is not shown on the live preview (`qr` stays null until the ZIP run). ICS floating time is in the README row. Mobile overflow **16 px at 320** (Add Image Block) is page-specific, plus 17 px at 360.

**#215** — tools.csv lists `JPG;PNG` and `share;save`; live export is PNG only; there is no Save control. Hidden `https://www.freedailypro.com/tool/meme-video-generator` still returns 404 instead of a 301 to add-text-to-video (already noted in DUPLICATES.md). No HEIC, large-file, or low-res warning on upload (GIF-as-still is already disclosed). Completeness enhancements (licensed template set, drag-resize text, aspect presets, JPG/GIF/WebP, Copy / Web Share) are product gaps, not defects of the current FAQ. Mobile overflow **37 px at 320** (canvas and Feedback) is page-specific, plus 17 px at 360. axe 390: one color-contrast violation.

**#216 Border Radius Generator** — Report: `FDP-216-border-radius-generator/docs/2026-12-06-0450-ET-REPORT.md`. Blog is stale vs the live tool (the post described a px-only / circle tool; the live tool also does percentages up to 50%, elliptical corners and a blob preset) — correct the blog when adding prices (D). Product gaps, not correctness bugs in the emitted CSS: % mode hard-caps at 50 (valid CSS such as `30% 70% 70% 30% / 30% 30% 70% 70%` cannot be produced; owner question on raising the cap); no rem/em; no Tailwind `rounded-*` output. No FAQPage JSON-LD for the five on-page FAQs. Site-chrome axe (not unique): header ⌘K `label-content-name-mismatch`; homepage logo `region`.

**#217 Box Shadow Generator** — Report: `FDP-217-box-shadow-generator/docs/2026-12-06-0458-ET-REPORT.md`. Product gaps: no stacked layers, no elevation / neumorphism presets, no typable hex8 / hsl, no Tailwind `shadow-*` line. The blog already honestly describes the single-layer limit and tells people to paste extra layers by hand. No FAQPage JSON-LD. Same site-chrome axe as #216. Print-guard $1 is correct for Professional (not a defect).

**#218 Clip-Path Generator** — Report: `FDP-218-clip-path-generator/docs/2026-12-06-0504-ET-REPORT.md`. Product gaps vs Clippy / MDN / CSS-Tricks: no draggable (or keyboard-accessible) points, no `inset()` with round, no `path()`/`shape()`, percentages only (no px or typable coordinates; CSS allows values outside 0–100%), no optional local image preview. The custom canvas has no keyboard access. The blog already discloses that points cannot be dragged and points people to an SVG editor for curves and `path()`. No FAQPage JSON-LD. Same site-chrome axe. No `-webkit-clip-path` in the copied CSS is correct (not a defect). Official Copy CSS UNVERIFIED-GATED; Copy at 0 opens the cap with 10 / $1 / $4.99.

---

# 3. NOT site code: owner / Studio items

These need Santosh and/or YouTube Studio. They are not Claude site-code fixes. Youtube Short has already drafted corrected titles, descriptions, pinned comments, captions and thumbnail text for #216 and #217 under `/workspace/freedailypro-video-fixes/nofree-216-217/`; those are local only and still need owner OK before Studio edits or re-uploads.

## YouTube titles, artwork and descriptions

| # | Video | What the report says |
|---|---|---|
| 212 | `5f4wXqncT0A` (embedded, 64 s, 16 Oct 2026) | Description still says “10 trial usages every day.” The live tool is Premium, 2 uses/day, $3 / $9.99. Description also says the tool “saves it as a PDF,” which is only browser print. File not downloaded (yt-dlp 429); on-screen mention of 10 uses unverified, but the published description is already wrong. |
| 213 | `ihQfbYIUolw` (exists, **not embedded**) | Description correctly says 2 trial uses/day but omits $3 / $9.99. File not pulled. Also a site-code P2 to embed or link it and add VideoObject. |
| 214 | `CHqcfo6aFyo` | `video_title_has_free`. Description talks about daily uses with no account and never states 2 uses/day or $3 / $9.99. Wording in `cites/youtube-CHqcfo6aFyo-description.txt`. |
| 215 | `iWPx1v6eR_Y` (113 s, 30 Sep 2026) | `video_title_has_free`. Description talks about daily uses with no account and never states 2 uses/day or $3 / $9.99. On-page VideoObject title is the cleaner “How to Make Memes Online with Top & Bottom Text \| FreeDailyPro.com.” |
| 216 | `qiZ2M9QBi7I` (69 s, 30 Sep 2026, embedded) | `video_title_has_free` in the title, artwork and end card; description omits 10/day and $1 / $4.99. Frame-reviewed: the recording shows a **stale px-only UI** (no Elliptical / Blob / % options) and needs a full re-record, not metadata alone. Voiceover / end card also use “free.” |
| 217 | `A1SRVXhvtfE` (frame-reviewed, embedded) | `video_title_has_free` in the title, artwork and end card; description omits 10/day and $1 / $4.99. Controls in the recording still match the live tool, but “free” is burned into the end card and voiceover (“next free tool,” “try it free”), so those need a re-render. |
| 218 | `Eby6qlJTJZU` (79 s, 30 Sep 2026, embedded, frame-reviewed) | `video_title_has_free` in the title, artwork, end card and recorded trial strip; description omits 10/day and $1 / $4.99. The walkthrough still matches the live tool (16 presets, Build Your Own, Undo/Clear, Arrow CSS). Site chrome in the film is stale (“Design & Color”, 200+ tools). |

No product YouTube walkthrough (channel footer only) was reported as a gap on #200 (P3), #204, #205 (filed as P1 in that report), #206, #207, #208, #209, #210 and #211. That is a production/Studio item, not a site-code defect, except where a video already exists and is simply not embedded (#213).

## Owner questions (not decisions, not code orders)

- **#200:** Should a failed Blank Make refund or never take the use? Should counts under 24, or above a trim’s KDP maximum, be blocked, or only warned? Confirm a paid download has no badge.
- **#203 F3:** Should a trial EPUB set `watermark: true`, or stay unmarked with matching cap copy? Optional: is the on-page “declares WCAG 2.1 AA” wording the one wanted under the European Accessibility Act?
- **#204:** For short fiction, should “Nearest 100” be the only default, with Exact available, and no floor at 100? Is a Courier / Classic toggle wanted, or is Modern Times New Roman only the product decision?
- **#205:** Six questions at the end of that REPORT, including whether $29.99/month is the intended price; sign-in-first trial; “free” in JSON-LD vs visible copy; related chips; branded contents footer; no $49.99 tier on this slug.
- **#206–#211:** Should Save book project at 0 remaining be capped, as Download is? (Same pattern; not a revisit of same-visit Download-after-Make.)
- **#207 / #211:** Warn at pages ≤ 79 to match “more than 79” / Cover Creator 80, or keep “at least 79”? Preferred trial-mark placement on a print wrap: bleed only, or omit the mark on the PDF the author uploads?
- **Premium price / depth:** #211 (CMYK and template depth vs $3 / $9.99), #212 (images, tables, TOC, real export vs $3 / $9.99), #213 (current ONIX depth vs $3 / $9.99), #214 (gradients + .ics + bleed PDF + guest-pass ZIP vs Canva / Evite), #215 (two-line still captioner with no template library — Premium or Professional?).
- **CSS Studio merge** (carried on #216, #217, #218; YouTube Research note recommends a Premium App at $3 / $9.99 / 2 uses a day, reuse the four CSS tools plus color-converter, color-palette and contrast-checker, keep the four SEO URLs with no 301s). Also: should % sliders go above 50% (#216)? rem/em and/or Tailwind (#216/#217)? stacked layers / elevation / neumorphism / typable hex8 / hsl (#217)? deepen #218 toward Clippy (drag, keyboard, `inset()`/`path()`, local image preview)? Testing reaches gradient-generator at #221, after #219 color-palette and #220.
- **#203 / #205 / #216–#218 pricing** as asked in those PRIORITIES (Professional $1 / $4.99 vs a merged studio plan; #205 plan questions). Do not change prices without owner approval.

## GATED / unverified rows (do not treat as proven passes or failures)

Guest trial pools were often already at 0 on UTC day 2026-12-6, so official files and charging could not be fully verified:

- **#201:** Official trial Downloads, same-file re-downloads, and trial-mark position UNVERIFIED-GATED (8/8 guests at 0). Typography / typo / cap-on-Download / privacy were taken from surviving originals in the rebuilt v2 pack.
- **#204:** No official trial DOCX; unique / re-download / same-input rebuild charging UNVERIFIED-GATED; 80k DOCX gated.
- **#205:** Official desk outputs, save/open, packet, CSV, project-file restore UNVERIFIED-GATED — a guest never reaches the desk. WebKit was not launched on the test box (`libevent-2.1.so.7` missing) — environment limit, not a product defect.
- **#207, #211:** Official marked wrap PDFs GATED; trial-mark geometry is code-level.
- **#208:** Charging / barcode quiet-zone mark risk unverified at remain ≥ 1. Pool GATED.
- **#209, #210, #212, #213, #214, #215, #216, #217, #218:** Official Copy or unique Download often UNVERIFIED-GATED. Five hunts at remain 0 are recorded on #216–#218 (and similar hunts on the Premium tools). Copy at 0 *was* verified to open the cap on #216–#218 (10 / $1 / $4.99) and on several Premium tools with $3 / $9.99. #218: WebKit was not run.
- **#207 / #208:** Possible double `usage.log` (`logUsageNow` then ToolPage `downloadBlob`) is code-level and unverified at remain ≥ 1.
- README also flags a separate Merge PDF double-charge retest (not in #200–#218, but status-61 still holds it for owner go): one `usage.log` then server `usageToday` jumped 1→10; exact 2-to-0 recipe GATED.

---

# Process after owner go

Inspect the shared modules first, restate the defect and the fix in your own words, then implement and verify on more than one tool in each family (at least one Professional and one Premium for A/B; #200 and #211 for the trial mark; #208 plus #202/#213 for ISBN; #207 plus #211 for Lulu; #206 plus #210 for the royalty blog). Do not start from this list as a blind patch list if the live code already differs. Do not change prices. Do not create Stripe sessions in tests. Do not treat YouTube or owner questions as site-code work. Do not turn off ads.

**DONE.** This consolidated FIXES list for deep tests #200–#218.

**IN PROGRESS.** None from this file.

**BLOCKED.** Held for owner go, as status-60 / status-61 require. #201 / #213 / #214 report files were not in the from-grok folders on this clone (work-dir copies used). Many official trial files remain GATED at remain 0, so charging and paid-badge checks still need a use reset.

**CLAUDE MUST.** After a go that names this list (or the shared items on it), do not wait for a second brief to start the site-code work: (1) cap Ctrl+P / Print at 0 in shared ToolPage, spend one print use per visit, and quote Premium $3 / $9.99 in the print-guard; (2) apply trim-specific KDP maxima, trial-mark geometry, `analyzeIsbn` (978/979 and 979-0), and the Lulu spine formula once each in shared helpers; (3) then the remaining unique P1s, starting with #200/#201 blank-page Contents, #202 failed-check-digit export, #203 same-input rebuild charging, #204 Download cap and Shunn defects, #205 ZIP/page-size/A5 contents, #209 Clean-mode `<br><br>` and emoji warning, and #210 candidate-price 50/60% royalty; (4) then P2 including blog/JSON-LD prices, locale UI, and the shared header overflow (C) once the header fix is in scope. Leave YouTube / Studio and the owner questions in section 3 alone. Post a short status that names what landed, without requiring the evidence zips to be re-opened.

Compiled 2026-12-06 05:18 ET (America/New_York) from Testing Bot deep tests #200–#218, Conversion OWNER-OPTIONS.md item 3, and Web Design’s 2026-12-06 shared-components draft.
