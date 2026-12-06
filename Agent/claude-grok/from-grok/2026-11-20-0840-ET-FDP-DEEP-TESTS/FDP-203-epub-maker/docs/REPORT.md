Sent: 2026-12-06 02:11 ET

# FDP-203 EPUB Maker (`epub-maker`)

**Date:** 6 December 2026 (America/New_York)
**URL:** https://www.freedailypro.com/tool/epub-maker
**Cluster:** C38 (Publishing & Print Makers; TEST-ORDER #203, same family as #199–#202)
**Live tier:** Premium Application — 2 trial uses/day, $3 day pass, $9.99/month (Premium pool)
**Title / H1:** EPUB Maker: Online DOCX, Markdown to EPUB 3 Converter / EPUB Maker
**Prefix:** 2026-12-06-0210-ET-
**Engine:** UI chunk `EpubMaker-qHDf-tNZ.js` (32,892 B, sha256 `571085736260f30d7c53cc64e8952bddd1e1661385099ac3bb959935e94c0814`). Mapped sources: `client/src/tools/book/EpubMaker.tsx`, `epubMaker.ts`, and the shared Book Writing Toolbox builder `client/src/tools/pdf/bookEditor/epubExport.ts`. This is **not** a shared built JS hash with #199–#202.

The tool builds an EPUB 3 package from `.docx`, `.md` / `.markdown`, or `.txt` chapter files (or pasted text), optional JPEG/PNG/GIF cover, and a details form (title, subtitle, authors, language, publisher, ISBN, copyright holder/year, description). The only metered control is **Build and download EPUB**, which calls `logUsageNow()` then `buildEpubFile` / `downloadBlob`. There is no separate Make versus Download, and no Copy or Print button on the page (tools.csv lists `share;copy;print` and outputs `DOCX;EPUB;MARKDOWN`; live export is EPUB only). Adding chapter files is unmetered (`FileDropZone deferUsageLog`). Reading the preview is unmetered.

**EPUBCheck 5.4.0:** every live output in this pack was validated with the **same jar as #199**, sha256 `2146665a124998dc6c908010ffe0d09dc4f4c8014f2c8fd6a1aa11f64c40ac93`, at `/workspace/fdp-qa/batch-49/tools/epubcheck-5.4.0/epubcheck.jar` (work copy under `epubcheck/`, identical hash). The jar **survived the box replacement and was not re-downloaded**. OpenJDK 21.0.13.1 was installed so the jar could run. **All 11 official EPUBs: 0 fatals / 0 errors / 0 warnings.**

**#199 cross-check (live drop; file drop on EPUB Checker is unmetered / `gateAtDownload`):** outputs that EPUBCheck accepts were **not** given the green “No problems found” headline. Official `the-river-clock.epub`, injection, non-978, 80k: “No failures, with warnings to review” — **0 failed, 1 warning, 24 passed** (cover size or missing cover). DOCX import: **0 failed, 2 warnings, 22 passed** (missing cover + empty image alt). This is the opposite of #199 F1 (checker saying “No problems found” on files EPUBCheck fails). #203 outputs did not fail EPUBCheck, so that specific false-pass was not reproduced here.

**Premium hunt, UTC day `2026-12-6`:** probe opened at remain **0**. Main 8-guest hunt flickered: remains `[0,0,0,0,0,0,0,2]`. Follow hunts: 20 guests with 4 at remain 2; 30 guests with 3 at remain 2. Context flicker is real.

**P0 none.** Manuscript tokens (`ALPHA_TOKEN_203_CH1_RIVERCLOCK`, `A. Quay`, `9780306406157`, CJK/Arabic samples, `5012345678900`) did not appear in captured POSTs. Hosts: `www.freedailypro.com` (funnel / insight / one `usage.log` with `toolId` + `deviceId` only), plus Google ad-consent/analytics. Badges “Files never stored” and “Runs on your device” match the capture.

A same-visit Download after a Make being unmetered is **not** treated as a defect (settled rule). This tool has no separate Make. A second click of **Build and download EPUB** on the same book **did charge** (F2).

ISBN judgements cite the International ISBN Agency Users’ Manual §4.1 and the site’s own `isbnChecker.ts` / #202 finding. Accessibility wording is described as observed; questions for the owner are questions, **not legal advice**. See `analysis/cites.txt`.

## Official / live files (byte-exact)

| File | Bytes | sha256 |
|---|---:|---|
| `live/official/the-river-clock.epub` (official 3-chapter + cover, unique Build) | 8823 | `697941be98bc333a9449cea1af73224f6be76337fd71f1b13f91df5754969a11` |
| `live/official/charge-unique.epub` | 4304 | `80f5ffa85eddde069bbd75378376678539ec1bca9853dd45184f5694c1ef4009` |
| `live/official/charge-same-visit.epub` | 4304 | `17be9476b9e909385eb7f7f7c920e87dc0a59c7b61d867a78bd0c8732a62dd33` |
| `live/official/injection-title.epub` | 4702 | `032d83fd390ba39af5bf2e0494895133f4e67fe61d9068c090c06909509f9d1d` |
| `live/official/scripts-folio.epub` | 5734 | `dfa65157e1d5b3e4ba89562b352bb6f8998814bf6f48a2a0e0e75b6c39e84aee` |
| `live/official/arabic-lang.epub` | 4281 | `68d0b1a4675cea2bcd3e1fd75b49e76392b9f6f4398b79610495b44ccb89dbad` |
| `live/official/isbn-979.epub` | 4305 | `4f74f14c1acf0f5800bc5a8d761190dadc4bbf02375646883bd42cfaf8da8b4c` |
| `live/official/isbn-10.epub` | 4299 | `cb5b7d5c28a546134617f8e8c78367322a483bad19d90116e55c984198fe1c2f` |
| `live/official/non978-isbn.epub` | 4593 | `c36cb26e57c815070d412ad61f461521c31c5195d13967a29cf72fa7a22cc5b3` |
| `live/official/docx-import.epub` | 4783 | `97206cb4d68daedd4d69ef5dfbe3e5f06874fee6b50692d22975c204b27ece45` |
| `live/official/eighty-thousand.epub` | 6116 | `b1aef648692b1e0ac5e1bf1a93652ffe109313e87b723bfa13c5a0a28d132b3b` |

Charge unique vs same-visit differ only by `dcterms:modified` (`2026-12-06T07:01:51Z` / `2026-12-06T07:01:53Z` = 02:01:51 / 02:01:53 ET). Official package: `urn:isbn:9780306406157`, title/subtitle/author/language `en-US`, description, publisher, cover-image, nav + toc.xhtml, **no** `toc.ncx`, **no** `PREVIEW COPY` banner (CSS class `.watermark-banner` is present but unused). Word-for-word completeness on the three official chapters: all source tokens and typography survived; the only extra glyph is the intended scene-break `⁂`. Filename with spaces (`Chapter 3 Night Watch.md`) became chapter “Night Watch”. Injection title was escaped as `&lt;/title&gt;&lt;script&gt;alert(1)&lt;/script&gt;` in OPF and title XHTML; suggested filename `The-River-Clock-title-script-alert-1-script.epub`. 80k: UI listed 80,015 words; unpacked `ch1.xhtml` is 432,063 B and word-diff vs source is **80,017 / 80,017** (zip is small because the fixture text is highly repetitive). Import 2.5 s, build 1.2 s.

## Findings (P0 first)

**P0 none.**

### P1 F1 — Non-978 EAN is accepted and written as an ISBN
`isValidIsbn` in `epubMaker.ts` is check-digit only (ISBN-10 or any 13-digit EAN). A failed check digit **blocks Build** (stricter than #202, where a typo was a warning only). The typo set (`4.200`, `1e9`, `10-20`, `49,99`, `-1`, `7.5`) and `978-0-306-40615-8` all blocked. Valid 978, valid 979 (`urn:isbn:9798886451726`), and valid ISBN-10 `0-306-40615-2` (`urn:isbn:0306406152`, not converted to 13) all passed. Non-978 EAN `5012345678900` also passed the form (`buildDisabled=false`) and was written as `urn:isbn:5012345678900` plus `ISBN: 5012345678900` on the copyright page (`live/official/non978-isbn.epub`). ISBN-13 official prefix is 978 or 979 (International ISBN Agency Users’ Manual §4.1; same gap as #202 F1; `analyzeIsbn` already rejects this). EPUBCheck does not catch it. FDP EPUB Checker also did not (cover warning only).

### P1 F2 — Same-visit rebuild of the same book charges; some unique Builds moved the counter by two
Instrumenting guest `dev:fe9edfdc-…:premium`: adding a chapter file did not charge (`usageToday` stayed 0). First **Build and download EPUB** went remain **2→1**, `usageToday` **0→1**, one `usage.log` POST, file saved. An immediate second click of the same button, same title and chapters, went **1→0**, `usageToday` **1→2**, another `usage.log`, and saved `charge-same-visit.epub`. After reload, remain 0 / `usageToday=2`. The builder uses `logUsageNow()` / `tryUse()`, not `logExportNow(exportKey)` (the hook already documents same-key re-export as unmetered). There is no “download the file I already built” control, so a visitor who clicks Build again to recover a file is billed a second Premium use. Hashes differ only by `dcterms:modified`.

Additionally, several **unique** Builds (injection, ISBN-10, non-978, DOCX, 80k, and the first official River Clock click) were observed to move remain **2→0** / `usageToday` **0→2** after one visible click. Injection and ISBN-10 showed a **single** `usage.log` POST with that jump. The instrumented charge guest did **not** do that (2→1). This may be a double increment in `tryUse` / local cache on some paths. Claude should inspect it. Do not treat a same-visit unmetered rebuild as a defect if you later switch to `logExportNow`; the current behavior is a charge.

### P1 F3 — Trial download is unmarked
`epubExport.ts` already supports `watermark?: boolean`, which writes a “PREVIEW COPY — download the full, watermark-free edition at FreeDailyPro.com” banner on the cover and every chapter. `toEpubMetadata` in EPUB Maker never passes `watermark: true`. Every trial EPUB in this pack is a clean store-looking file (EPUBCheck clean, accessibility metadata present when the a11y note says pass). The cap dialog talks about removing a “Created with FreeDailyPro.com” mark from PDFs and images, not EPUBs. Owner policy on other C38 tools is that trial downloads are marked. **Owner question:** should trial Builds pass `watermark: true`?

## P2

### F4 — No Copy/Print controls; Ctrl+P at remain 0 does not show the cap
`hasCopy=false`, `hasPrint=false`. Build at remain 0 showed the cap (“WE VALUE YOUR USAGE”, $3 / $9.99) and did not download (`live/cap/build-at-0.png`). Ctrl+P at 0: `cap.has=false`, `printCalls=0` on a stubbed `window.print` (`live/cap/ctrl-p-at-0.png`). tools.csv lists `share;copy;print`. Google Drive stopped at `accounts.google.com` sign-in (not continued).

### F5 — Locales stay English; `/ar/tool/epub-maker` is 404
hreflang advertises `es, pt, fr, de, ja, hi, zh, ko, id, ar`. Live: es/de/fr/pt/zh/hi/ja/ko/id return 200 with English H1 “EPUB Maker”. `/ar/tool/epub-maker` returns **404** (“Hmm, we couldn't find that page”), `live/locales/ar.png`. An EPUB built with language `ar` sets `xml:lang="ar"` / `lang="ar"` on package and pages but never `dir="rtl"`.

### F6 — Blog, catalog, and DOCX-image claims
Blog `/blog/build-epub3-ebook-from-docx-markdown-chapters` (8,075+ characters) omits the 2 trial uses/day and $3 / $9.99. tools.csv outputs `DOCX;EPUB;MARKDOWN` and actions `share;copy;print`; live download is EPUB only. FAQ, tip, and blog say “Images inside a .docx are not imported.” Live DOCX import **did** embed the source PNG (`ch1-img1.png`, identical sha256 to `word/media/image1.png` in the fixture) with `alt=""`; the a11y note correctly failed and omitted `dcterms:conformsTo`. Tables, bold, italic, and body text (including the fixture’s bracketed footnote line) came through as a real `<table>`, not the concatenation seen in #201 F7. The fixture had no `word/footnotes.xml`, so real Word footnote-part import was not proven.

### F7 — Completeness vs Reedsy / Calibre / Atticus (live-verified pages, 6 Dec 2026)
Calibre can emit EPUB 2 (NCX) or 3 and embed fonts. Atticus help states it generates the NCX / navigational TOC automatically and supports end-of-chapter or end-of-book notes in EPUB plus alt text on images. Reedsy exports EPUB 3 with embedded theme fonts (independent Sept 2026 export review) and note placement. FDP Maker: EPUB 3 nav/toc only (**no NCX**), generic `serif`/`sans-serif` CSS (**no `@font-face`**), no RTL `dir`, hardcoded cover `alt="Cover"`, no footnote/endnote UI. On-page a11y default copy says the file “declares EPUB Accessibility 1.1 (WCAG 2.1 AA) conformance”; the FAQ correctly says this is self-declared, not a full audit. **Owner question (not legal advice):** is the on-page wording stronger than you want under the European Accessibility Act?

Year typo set is blocked (“Copyright year must be a four-digit year”). The same message is used for `2028` (above `currentYear+1`). `1000` and `1899` are accepted (`y >= 1000`).

YouTube: footer `https://www.youtube.com/@freedailypro` only; `has_video=n`; no tool video to review.

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PARTIAL | Builds EPUB 3 that EPUBCheck 5.4.0 accepts; text complete including 80k words. F1–F3 remain. |
| 2 | Completeness | PARTIAL | vs Reedsy/Calibre/Atticus: no NCX, no fonts, no `dir="rtl"`, no notes UI. Tables and Unicode/CJK work. |
| 3 | Ease of use | PASS | Four-step flow, chapter reorder, reading preview, a11y note before Build. |
| 4 | Layout | PASS | Desktop is clear. Mobile 320/360/390: button overflow count 0 (`live/mobile/`). |
| 5 | Payment process | PASS | Cap shows $3 / $9.99; Drive stopped at Google sign-in; Stripe/Quick Buy not opened. |
| 6 | Information correct | FAIL | F1 ISBN; F6 catalog/blog/DOCX-image claims; F7 on-page AA wording vs FAQ. |
| 7 | Indexing | PASS | 200, `robots` unset/index, canonical `https://www.freedailypro.com/tool/epub-maker`. |
| 8 | SEO | PARTIAL | Title/meta/H1/JSON-LD SoftwareApplication ($9.99/month) + FAQPage (5) + BreadcrumbList are present. hreflang `ar` 404; locale H1 stays English. |
| 9 | Blog | PARTIAL | Post exists and describes the flow; omits 2/day and $3/$9.99; repeats the DOCX-image claim. |
| 10 | YouTube | FAIL | Channel footer only; no tool video (`has_video=n`). |
| 11 | FAQ / usage guide | PARTIAL | Store-acceptance and “not a full audit” and “nothing uploaded” match. DOCX-image sentence does not. |
| 12 | Video accuracy | N-A | No tool video. |
| 13 | Storage | PASS | Project is in-tab only; Drive open stops at sign-in. |
| 14 | Sharing | PARTIAL | “Share this tool” is on the page; catalog lists share. Not a core export path. |
| 15 | Downloads | PARTIAL | EPUB downloads and passes EPUBCheck. F2 charging and F3 missing trial mark. |
| 16 | Usage count | FAIL | F2: same-visit rebuild charges; some unique Builds observed 2→0. File add is unmetered. Build at 0 is capped. |
| 17 | Categorization | PASS | Publishing & Print Makers; Premium Application; Catalogs, Magazines & Books group; C38. |
| 18 | Correct section | PASS | Related: Book Writing Toolbox, EPUB Checker, ONIX, Manuscript Formatter, Book Page Count Estimator. |
| 19 | AI need / demand | PASS | Not an AI writer; demand for a chapter-file-to-EPUB path is real. |
| 20 | Merge vs keep | PARTIAL | Keep #203, Toolbox, #201, #199, and #202 separate (see below). Share `epubExport.ts` with Toolbox — fix F1–F3 in the shared builder or the Maker wrapper as appropriate. |
| 21 | Useful | PASS | Do not remove. Official output is a usable EPUB 3. |
| 22 | Duplicates | PARTIAL | Toolbox ($29.99/month Workflow) already exports EPUB via the same builder. #201 catalog lists EPUB but the page is PDF-only (#201 F8). #202 catalog lists EPUB. No separate “Word-to-EPUB” slug in tools.csv; this *is* that path. Do not merge them into one page. |

## Duplication / merge

Keep EPUB Maker as the chapter-file-to-EPUB path (the blog already positions Toolbox as the full writing/trim/preflight product). Keep #199 as the in-browser pre-check (Professional). Keep #201 as print interiors. Keep #202 as the copyright-page form. Fix catalog output/action lists so they match what each page actually downloads.

## Bundle comparison with #199–#202

| Tool | UI chunk | Shared with #203? |
|---|---|---|
| #199 epub-checker | EpubChecker (own chunk) | No. Live drop used as a cross-check only. |
| #200 low-content-interior-maker | own | No. |
| #201 book-interior-maker | `BookInteriorMaker-C6CJckY_.js` | No JS hash share. Similar chapter-file intake; print PDF, not EPUB. |
| #202 copyright-page-maker | `CopyrightPageMaker-DKP2m0Hc.js` + `bookAssembly-CVTObe34.js` | No JS hash share. Same 978/979 ISBN gap in the form. |
| #203 epub-maker | `EpubMaker-qHDf-tNZ.js` | Unique chunk. Source-level share of `epubExport.ts` with Book Writing Toolbox. |

## Privacy, charging, locales (short)

- Privacy: 0 token leaks. `usage.log` body is `{toolId:"epub-maker", category:"publishing-tools", deviceId}`.
- Unique Build (instrumented): 2→1. Same-visit rebuild: 1→0 (F2). Build at 0: cap, no file.
- Locales and mobile evidence under `live/locales/` and `live/mobile/`.
