Sent: 2026-12-06 01:25 ET

Sent: 2026-12-06 01:24 ET (America/New_York)

# FDP-201 Book Interior Maker (`book-interior-maker`)

**Date:** 6 December 2026 (America/New_York)
**URL:** https://www.freedailypro.com/tool/book-interior-maker
**Cluster:** C38 (Book interiors and manuscripts; TEST-ORDER #201, same cluster as #199 and #200)
**Live tier:** Premium Application — 2 trial uses/day, $3 day pass, $9.99/month (Premium pool, separate from Professional)
**Title / H1:** Book Interior Maker: Manuscript to Print-Style PDF | FreeDailyPro / Book Interior Maker
**Prefix:** 2026-12-06-0124-ET-
**Engine:** UI `BookInteriorMaker-C6CJckY_.js` (19,655 B, sha256 `86e3054ca6fb73a792aa92f0baf205b9ac8615cafa18af9f8c3bc1b8b84d9e25`). Shared typesetter `bookInteriorMaker-CDE2guJg.js` (17,742 B, sha256 `3ac678debcea841a46fa9c6051e3b8546297b18be42082aecee4bfb121baea1b`) is **byte-identical to #200**. Shared `bookAssembly-CiPoN1OT.js` (18,144 B, sha256 `a1c858858475e731bafff16be91e84a2fbb08c1e5d2e95129a816c74f63ea36f`) is also identical to #200. Compliance `retailerCompliance-cp5JznAX.js` (9,170 B, sha256 `fe1d56af119fe515e972e8d87676002c6dcc770a78946c586e3bea4dcea371c6`). Sources: `BookInteriorMaker.tsx`, `bookInteriorMaker.ts` (`MAX_PAGES = 1500`, `kdpGutterIn`, `layoutBook`, `buildInteriorPdf`, `interiorChecks`), `bookAssembly.ts`, `retailerCompliance.ts` (`checkKdpCompliance`).

This tool typesets a manuscript (paste, or `.docx` / `.md` / `.txt`) into a print-style interior PDF in the tab: trim size, platform gutters, Literata (embedded) or Times/Helvetica (standard, not embedded), title and copyright pages, running heads, outer or centred page numbers, optional chapter-on-right blank versos, and a two-page spread preview. **Build interior is unmetered.** **Download interior PDF** is the trial use (`logUsageNow` then `downloadBlob`). There is no EPUB button on this page (tools.csv lists EPUB; the Book Writing Toolbox CTA is the path that mentions EPUB export).

KDP numbers come from Amazon’s help page [Set Trim Size, Bleed, and Margins](https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6), fetched 6 December 2026: inside gutter 0.375 / 0.5 / 0.625 / 0.75 / 0.875 in for the 24–150, 151–300, 301–500, 501–700 and 701–828 bands; outside/top/bottom at least 0.25 in without bleed (0.375 in with bleed); bleed adds 0.125 in to width and 0.25 in to height; 8.5×11 and 8.5×8.5 black ink / white paper stop at **590** pages (cream 550); 8.25×6 and 8.25×8.25 stop at 800; most other regular trims at 828; paperback minimum 24.

**Premium hunt, UTC day `2026-12-6`:** the first probe and all 8 later guests opened at remain **0**, `usageToday` 2, `limit` 2, `tier` premium, each with a distinct `dev:…:premium` scope (no remain-2 flicker in this hunt). Possible causes: the shared Premium pool for this visitor/IP was already spent earlier the same UTC day (other Premium tools were tested), or new scopes are pre-seeded at 0. **Official trial Downloads, same-file re-downloads, and the trial-mark position were not captured (UNVERIFIED-GATED).** Build is unmetered and was tested at remain 0. Preview PDF bytes were taken from the in-memory Build result (the same bytes the spread preview uses) and are **unmarked**. They are not a trial Download. Paid cleanliness is unverified (no payment).

**P0 none.** No manuscript tokens (`ALPHA_TOKEN_201`, title, author, CJK, Arabic) appeared in captured POSTs. Badges: “Files never stored” and “Runs on your device.” Google Drive was clicked once and stopped at the Google sign-in screen; nothing was uploaded.

The serious product gaps are: chapter-on-right **blank spacer pages have no Contents stream** (F1); `checkKdpCompliance` has **no trim-specific maxima** (8.5×11 / 8.5×8.5 still “pass” up to 828; over 828 is only a warning; typeset cap is 1500) and Letter is described as “not one of KDP’s real paperback trim sizes” even though KDP lists 8.5×11 with a 590-page cap (F2); the **trial badge was not live-measured** here because Download was gated, but this tool uses the same `downloadBlob` / `markPdf` path as #200, where the badge sat in the 0.25 in unsafe zone and the verso gutter (F3, unverified on this tool). Ctrl+P at 0 did not show the cap (F4).

## Official / preview files (byte-exact)

Times are America/New_York (EST). `CreationDate` is stored as UTC `D:…Z`; `pdfinfo` in this zone shows the local clock (same treatment as #200: PASS for the local PDF date rule).

| File | Bytes | Time (America/New_York) | Charge | Notes |
|---|---:|---|---|---|
| `preview-unmarked-river-clock-6x9.pdf` | 316652 | 01:19:03 EST | Build 0→0 (unmetered). Not a Download. | Official typography manuscript, 10,095 words, 3 chapters. 31 pages, 6×9 in (MediaBox 432×648 pt). No TrimBox, no BleedBox. Title “The River Clock”, Author “A. Quay”. Chapter starts 3, 13, 23 (all recto). Blank verso at physical page 22 with **no Contents**. Literata Regular/Bold/Italic embedded (CID TrueType, Identity-H, not subset). Gutters: recto x_min 54 pt (0.75 in inside), verso x_min 36 pt (0.5 in outside). sha256 `455bbea0a615eb5a932a3dbcf4ae469fd7d8361ffa9990d606fef2d538e6cb7e`. Suggested download name would be `the-river-clock-interior.pdf`. |
| `preview-unmarked-times-6x9.pdf` | 233375 | 01:19:07 EST | Build 0→0 | Times, 25 pages. 63 characters replaced with “?”. Warning that Times is not embedded. sha256 `b037cd377e66c90340efe8874542015488a9f4e50e044ca33fa9669641e26847`. |
| `preview-unmarked-letter-8.5x11.pdf` | 312098 | 01:19:07 EST | Build 0→0 | US Letter, 19 pages, MediaBox 612×792 pt. KDP check: trim **warning** (document size, “not one of KDP’s real paperback trim sizes”), page count **fail** (19 < 24). sha256 `762f2bef8af129372b120584520f396128da137f829387978babbeb58f7cce02`. |
| `river-clock-project.json` | 453 | 01:19:06 EST | Save book project 0→0, unmetered | Suggested name `The_River_Clock.book.json`. sha256 `7d45118e8c56a90025413fe771586216da62f19c90d80e6742bc3b3d6277223d`. |
| `live/docx/preview-docx.pdf` | (isolated follow-up) | 01:22:28 EST | Build 0→0 | Styled DOCX import. 3 pages. Heading 1 became the chapter title. Bold/italic and body tokens kept. Image omitted (no XObject). Table not laid out; cell text concatenated (F7). |

A unique trial Download, a same-file re-download, and a marked trial PDF were not captured.

## Findings

### P0
None. Manuscript text did not leave the device in captured app POSTs. Drive OAuth was not completed.

### P1

**F1 — Blank chapter-spacer pages have no Contents stream.** When “Chapters start on a right-hand page” is on, `layoutBook` inserts `{ ops: [], kind: "blank" }` and `buildInteriorPdf` calls `pdf.addPage` with no drawing ops. Official 6×9 preview page 22 is visually blank, has a MediaBox, and **no Contents key**. Generation succeeds (unlike #200’s blank kind, which threw `Can't embed page with missing Contents` and still charged). KDP or a preflight tool may still reject a page with a missing Contents stream. The FAQ is right that blank pages carry no running head or page number.

**F2 — No trim-specific KDP page maxima; Letter wording is wrong.** `MAX_PAGES` is 1500 for every trim. `checkKdpCompliance` fails below 24, **passes 24–828** (including 8.5×8.5 and any non-document trim), and only **warns** above 828. Letter/A4 get a trim warning: “not one of KDP’s real paperback trim sizes.” Official KDP help (fetched 6 Dec 2026) lists 8.5×11 as a paperback trim with a **590**-page cap for black ink / white paper (550 cream) and 8.5×8.5 the same 590 cap. A 591–828-page 8.5×8.5 file would still be labelled “within KDP’s supported range.” 80k-word build: 192 pages at 6×9, check correctly passed and the 0.75 in inside margin met the 0.5 in band.

**F3 — Trial mark position and paid cleanliness unverified.** Download was gated at remain 0. The live Download path is `downloadBlob` without `free: true`, which marks a trial file. #200 measured that badge at about 0.14 in from the trim (inside the 0.25 in unsafe zone and in the verso gutter). Carry this over as **likely the same pipeline, not live-measured on #201.** Paid downloads are supposed to be clean; payment was not tested. Book Writing Toolbox’s preview watermark is intentional; this test did not open the Workflow product.

### P2

**F4 — Ctrl+P at 0 does not show the cap.** Download at remain 0 showed the cap: “Today’s trial uses are used up, so generating was not done. Your input is still here and nothing was lost. Trial uses start again at midnight UTC, or see the pass options.” The dialog includes **$3** and **$9.99**. No file was saved. Ctrl+P at 0: no cap dialog, remain stayed 0, `window.print` not intercepted. No on-page Print button. Owner decision 2026-12-05: the cap should also cover print.

**F5 — Locales and mobile overflow (same pattern as #200).** `/ar/tool/book-interior-maker` is **404** (“Hmm, we couldn’t find that page”). `/es` `/de` `/fr` `/pt` `/zh` `/hi` `/ja` return 200 with `lang` set, but the H1 stays English “Book Interior Maker.” Overflow: 320 px scrollWidth 329 (1 node over); 360 px scrollWidth 377 (2 nodes); 390 px clean.

**F6 — FAQ vs live script handling.** FAQ: “Literata, the default, covers Latin, Greek and Cyrillic, and the browser draws other scripts as small pictures.” Live Literata 6×9 page 3: Latin accents, curly quotes, em/en dashes and a unicode ellipsis are in the text layer; Greek and Cyrillic are **visible but rasterised** (text layer shows “.”); CJK, Hangul, Arabic and emoji are rasters (10 RGB images, height 128 px, sharp enough for print). `=1+2` after the Arabic raster stayed `=1+2` (the #200 mixed-bidi `2+1=` title bug was not reproduced here). Times build warned “63 characters the chosen font cannot draw were replaced with ‘?’” and that Times is not embedded — that path matches the FAQ.

**F7 — DOCX tables are flattened, not omitted.** FAQ/blog: “Images and tables in a .docx are not.” The test image was omitted (no XObject; surrounding sentences kept). Table **cell text was concatenated** into one garbled paragraph (`NamePageNoteAlpha1row oneBeta2DOCX_TABLE_201`). A real Word footnote part was not constructed in this pass; literal bracket text in the paragraph was kept. Heading 1 correctly became the chapter title; bold/italic and `DOCX_TOKEN_201_STYLES` survived.

**F8 — Catalog lists EPUB; the page does not export EPUB.** tools.csv outputs are EPUB;PDF. The Result panel only has “Download interior PDF.” The Workflow CTA (“KEEP THE WHOLE PROJECT”) points at Book Writing Toolbox and mentions EPUB export there. This is a catalog / completeness mismatch, not a silent broken button.

## Charging (measured)

- Build interior: unmetered (official 10k-word book 0→0 in 1,757 ms; typo builds; Times; Letter; 80k; DOCX). Matches the blog: “The download is what uses a trial use. Building and previewing do not.”
- Save book project: unmetered at 0, 453 B JSON.
- Download at 0: cap, no file, $3 / $9.99 present.
- Unique Download and same-file re-download: **UNVERIFIED-GATED.**
- Copy: no Copy of the PDF on the result panel (Save is the project JSON).

## Typography and completeness (6×9 Literata preview)

- Chapter detection from `# ` headings: three chapters, starts 3 / 13 / 23, all recto. A blank verso was inserted only when the previous chapter ended on a recto (page 22).
- Title page (recto) and copyright (verso) unnumbered; body numbers start at 1 on the first chapter opener. Running heads are off on openers and blank pages, as claimed. Openers **do** carry a page number (not claimed to be suppressed).
- No TOC and no roman front-matter numerals in the UI or the file (not claimed).
- `pdftotext` vs source: all three unique chapter markers and all 120 filler lines (`… line 1`–`line 40`) are present. No dropped paragraph at page breaks was found. CJK/Arabic/emoji/Greek/Cyrillic are not in the text layer (rasters).
- Odd-count warning shown (31 pages). KDP check: trim pass, 31 pages “within supported range,” inside 0.75 in meets 0.375 in.
- 80,022-word Markdown: 6-chapter file imported in 1,535 ms, built in 6,314 ms, **192 pages**, no freeze. Check: 192 pages pass; inside 0.75 in meets the 0.5 in (151–300) minimum.

## Completeness vs Atticus / Vellum / Reedsy Book Editor

Live-checked against Atticus help (custom theme, front matter, TOC, roman numerals, drop caps, hyphenation, footnotes/endnotes, EPUB+PDF, 2026 articles) and public 2026 Atticus vs Vellum / Reedsy comparisons. This tool, verified on the live page and in the output, does **not** offer a generated TOC, roman front-matter page numbers, drop caps, hyphenation (blog states this), footnotes/endnotes as notes, image or table layout, or an EPUB download. Those absences are mostly disclosed and are not logged as defects except F7 (flattened table text) and F8 (catalog EPUB). It does offer in-browser typesetting, KDP gutter scaling with a rebuild when the count changes band, chapter-on-right, running heads, and an embedded text font (Literata).

## Duplication (C38)

Keep this Premium manuscript typesetter. Keep #200 Low-Content Book Interior Maker (Professional; lined/dot/graph/checklist; different UI, same shared `bookInteriorMaker` / `bookAssembly` hashes). Keep Book Writing Toolbox as the $29.99/month Workflow product (write, format, EPUB; preview watermark intentional; paid download not tested). Keep Word to PDF (generic conversion) and EPUB Maker (ebook package). Do not fold #201 only into the Toolbox. Point EPUB-seeking authors at the Toolbox, and fix the tools.csv output list (F8).

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Tool loads | PASS | H1, chapter import, title/copyright, platform/trim/type, Build, Premium chip, trial strip “2 uses/day · 0 remaining today,” Toolbox CTA, related Low-Content / Copyright / ISBN / Spine. `serviceWorkers: 'block'` did not freeze the page. |
| 2 | Core function | PARTIAL | Typesets a manuscript to a trim-correct interior with chapter detection, recto starts, running heads and body page numbers. Blank spacers have no Contents (F1). No trim-specific max (F2). Preview unmarked bytes measured; trial Download gated. |
| 3 | Input validation | PASS | Font size 7–18, line spacing 1.0–2.5, margins 0–3 in. Strict typo set: `4.200`, `1e9`, `10-20`, `49,99`, `-1` rejected (range or non-finite; `10-20` / `49,99` show empty). `7.5` is accepted for font size (in range) and rejected for line spacing and margins. No use spent. |
| 4 | Output correctness | PARTIAL | 6×9 MediaBox 432×648 pt; Letter 612×792 pt. No TrimBox/BleedBox (no bleed control). Default gutters measured 0.75 in inside / 0.5 in outside. F1 blank Contents; F2 maxima; F3 mark unverified. |
| 5 | Units and scale | PASS | Margins and trims are inches; type is points; geometry uses 72 pt per inch. Page number / running head sit at 29.7 pt (0.4125 in) from the trim, above the 0.25 in unsafe floor at the default 0.75 in top/bottom. |
| 6 | Persistence | PASS | Fields are in-memory (`useState`); a reload clears unsaved chapters. Save book project writes a local JSON and offers “Use the project from this visit.” Drive was not signed in. |
| 7 | Privacy | PASS | 0 leaks of manuscript tokens in captured POSTs (insight.hit and ad-consent only). On-device / never-stored badges match this run. P0 none. |
| 8 | Escaping | PASS | Curly quotes, dashes and `<` not applicable as HTML. `#` headings are chapters, not injection. Mixed Arabic + `=1+2` did not reverse to `2+1=` in this file (F6 notes rasters). |
| 9 | SEO / indexing | PASS | Indexable, self canonical, hreflang without `ar` (matches the 404). JSON-LD SoftwareApplication at $9.99 / month only, plus FAQPage (5 questions). |
| 10 | FAQ / blog accuracy | PARTIAL | Blog states the Premium 2-trial-uses/day pool and $3 / $9.99, and that only Download uses a trial use. Worked example (20,000 words Times 6×9 → 81 pages; 60,000 → 202 pages) is a guide, not contradicted by this Literata run. FAQ Greek/Cyrillic claim does not match live rasters (F6). No trim maxima in blog/FAQ (F2). tools.csv EPUB (F8). |
| 11 | Pricing display | PASS | Hero: “Premium application · 2 trial uses a day · $3 day pass or $9.99 a month,” Day pass $3 and Monthly $9.99 Quick Buy, and an “Ad-free: $3 day pass · $9.99/month” control. Premium chip present. Cap at 0 shows $3 and $9.99. |
| 12 | Paywall / cap | PARTIAL | Download at 0 shows the cap and does not save a file. Ctrl+P at 0 does not (F4). No email or Stripe was submitted. |
| 13 | Trial mark | N-A | UNVERIFIED-GATED. No marked file. Likely the same `markPdf` path as #200 (F3). Preview bytes are unmarked, as expected. |
| 14 | Sharing | PASS | “Share this tool” is present. No PDF share was relied on. |
| 15 | Downloads | PARTIAL | Preview/unmarked PDFs captured byte-exact (table). Trial Download and same-file re-download not captured. Official typography file typeset in 1,757 ms, 316,652 B, 31 pages. |
| 16 | Usage count | PARTIAL | Build and Save project do not spend a use (measured at 0). Unique Download / same-file re-download UNVERIFIED-GATED. Failed typo Builds did not charge. |
| 17 | Categorization in section | PASS | Breadcrumb Publishing & Print Makers, Premium chip, TEST-ORDER Premium / C38, JSON-LD $9.99/mo. |
| 18 | Correct site section | PASS | A manuscript-to-print-interior tool belongs with the C38 publishing tools. Book Writing Toolbox remains the $29.99/month Workflow product. |
| 19 | AI need and demand | PASS | Authors need a private, in-tab way to typeset a manuscript to a KDP-style interior before upload. |
| 20 | Merge better? | PASS | Keep this Premium tool beside #200 and the Toolbox. Do not merge them. Fix the EPUB catalog row and keep the Toolbox CTA (F8). |
| 21 | Accessibility | PARTIAL | Labels and numbered sections are present. Overflow at 320/360 (F5). Locale pages keep the English H1; `/ar` is 404. |
| 22 | Trust and claims | PARTIAL | “Print-style interior,” in-browser typesetting, and gutter-by-page-count hold for the measured 6×9 file, except F1 and F2. “Runs on your device” / files never stored matched the capture. “Will KDP accept the PDF?” FAQ correctly refuses to promise and tells the author to use the platform previewer. |

## Open questions (for the owner)

1. Should blank spacer pages write an empty Contents stream so preflight tools do not reject them (F1)?
2. Should `checkKdpCompliance` use KDP’s trim-specific page caps (590 / 800 / 828 / cream 550) and treat 8.5×11 as a real KDP trim with a 590-page cap (F2)?
3. Once a Premium use is available: confirm unique Download charging, same-file re-download (same bytes, no second charge), trial-mark position, and that a paid file is unmarked.
4. Should Ctrl+P (and any future Print control) show the cap at 0, as decided on 5 December 2026 (F4)?
5. Should the FAQ say Literata also rasters Greek and Cyrillic, or should those scripts be drawn from the font (F6)?
6. For DOCX tables, should cell text be dropped with a notice, or laid out as a simple grid, rather than concatenated (F7)?
7. Should tools.csv (and any sitemap) stop listing EPUB as an output of this tool (F8)?
8. `/ar` 404 and English H1 on other locales (F5) — same pattern as #200.

## What Claude must do

See `INSTRUCTIONS.md`. Primary fixes: empty Contents on blank pages (F1); trim-specific KDP maxima and Letter wording (F2); cap on print at 0 (F4). Then FAQ Greek/Cyrillic (F6), DOCX table flattening (F7), catalog EPUB (F8), locales/overflow (F5). After that, a rerun with a Premium guest that still has uses, to close F3 and the charging/same-file rows.

**DONE** — deep test packed for #201. Official trial Downloads were UNVERIFIED-GATED; typography, KDP geometry, completeness, cap-on-Download, typo, 80k, DOCX, privacy, locales and mobile were measured from unmetered Builds and preview bytes.
