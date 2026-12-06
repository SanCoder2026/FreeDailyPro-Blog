Sent: 2026-12-06 01:03 ET

# FDP-200 Low-Content Book Interior Maker (`low-content-interior-maker`)

**Date:** 6 December 2026 (America/New_York)
**URL:** https://www.freedailypro.com/tool/low-content-interior-maker
**Cluster:** C38 (Book interiors and manuscripts; TEST-ORDER #200, Professional)
**Live tier:** Professional Tool — 10 trial uses/day, $1 day pass, $4.99/month (Professional pool)
**Title / H1:** Notebook Interior Maker: Lined, Dot Grid, Graph PDF / Low-Content Book Interior Maker
**Prefix:** 2026-12-06-0052-ET-
**Engine:** `LowContentInteriorMaker-B-klvDMm.js` (10,390 B, sha256 `0e9ff48b768c2ad2c7a05c8c3bc55138a82d89bbaa3207eddcb0c200a137c26a`), sources `lowContent.ts` and `LowContentInteriorMaker.tsx`. Gutter helper `kdpGutterIn` in `bookInteriorMaker.ts`. Trim list from `bookSpine.ts`. Trial mark from `trialMark.ts` (`markPdf`) on official download.

This tool builds a print-ready paperback interior PDF in the tab: lined, dot-grid, graph, checklist or blank pages at a chosen KDP-style trim, with the inside margin raised to the usual print-on-demand gutter for the page count and mirrored on left and right pages. There is no bleed control (Limitations say patterns stop inside the margins). “Make interior” is the first metered action of a visit; later Makes in the same visit are unmetered; each unique Download PDF takes one further use; a same-file re-download does not charge and returns identical bytes. Preview is a page strip (first 60 thumbnails). Official files are named `{kind}-interior-{trim}-{pages}p.pdf`.

KDP numbers in this report come from Amazon’s help page [Set Trim Size, Bleed, and Margins](https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6), fetched 6 December 2026: inside gutter 0.375 / 0.5 / 0.625 / 0.75 / 0.875 in for the 24–150, 151–300, 301–500, 501–700 and 701–828 bands; outside/top/bottom at least 0.25 in without bleed (0.375 in with bleed); bleed adds 0.125 in to width and 0.25 in to height; 8.5×11 and 8.5×8.5 black ink / white paper stop at 590 pages, not 828.

Pool flicker is real on UTC day `2026-12-6`. First hunt (00:51 EST): 7 contexts at remain 0, one at 10 (`dev:f99bcd13-…`). Follow hunt (00:56 EST): 7 at 0, one at 10 (`dev:cdbbf719-…`). Official PDFs were captured from those two full-use guests. **P0 none.**

The serious product gaps are: Blank interiors throw `Can't embed page with missing Contents` and still spend a use (F1); 8.5×11 and 8.5×8.5 accept 828 pages with no trim-specific warning, and an official 828-page 8.5×11 PDF was saved (F2); the trial badge sits closer than 0.25 in to the trim (and in the gutter on verso pages), so a trial file can fail KDP margin review (F3). Paid downloads are supposed to drop the mark; payment was not tested.

## Official files (byte-exact)

Times are America/New_York (EST). CreationDate in the file is stored as UTC `…Z`; `pdfinfo` in this zone shows the local clock.

| File | Bytes | Time (America/New_York) | Charge | Notes |
|---|---:|---|---|---|
| `official-lined-6x9-110p.pdf` | 104307 | 00:52:22 EST | Make 10→9; Download stayed 9; re-download 9→9, identical sha256 | Default 6×9, 110 pages, margin 0.5 in, spacing 0.3125 in exact. MediaBox 432×648 pt (6×9 in). No TrimBox/BleedBox. Inside and outside 0.5 in both sides (margin already above the 0.375 in gutter). sha256 `00c9937d29a9f24cc696ef761c53c43393c03ab07d7c3ccb1cd8456ca7c9e60c`. Suggested name `lined-interior-6x9-110p.pdf`. |
| `official-lined-6x9-150p-m025.pdf` | 141497 | 00:52:24 EST | Make 9→9; Download 9→8; re-download 8→8, identical | 150 pages, outside margin 0.25 in. Recto inside 0.375 in, verso inside 0.375 in / outside 0.25 in — matches the 24–150 KDP band. sha256 `706e800e8aa5f822107f8367582c4234f06a7c560e622b0ff1f775c080d4e159`. |
| `official-lined-6x9-151p-m025.pdf` | 142392 | 00:52:26 EST | Make 8→8; Download 8→7; re-download 7→7, identical | 151 pages (odd; on-page notice shown). Recto inside 0.5 in, verso outside 0.25 in / inside 0.5 in — matches the 151–300 band. sha256 `ea8ac5c0bb453033f891a212dc20e131acd58a4c802dad91c0e2ddbfe7476bf1`. |
| `official-lined-6x9-24p.pdf` | 24953 | 00:52:27 EST | Make 7→7; Download 7→6; re-download 6→6, identical | Minimum KDP paperback count, even. sha256 `8557f4d21656ea45d83688bb0afe1d48e28e49be317b2ed084fb8dba434e629b`. |
| `official-lined-6x9-25p-odd.pdf` | 25869 | 00:52:29 EST | Make 6→6; Download 6→5; re-download 5→5, identical | 25 pages as requested (not rounded). Notice: “An odd page count leaves a blank last side.” sha256 `c813e19340e03309e8f6ad58ad6e171ab72cdcbfd8e71824407ffbcc9a02c7c2`. |
| `official-lined-6x9-24p-unicode-owner.pdf` | 38796 | 00:52:30 EST | Make 5→5; Download 5→4; re-download 4→4, identical | Owner page on; title `日記📚الميناء =1+2 <b>`. PDF Title field keeps the logical string. Page 1 draws the title as a PNG (CJK, emoji and Arabic visible). `<b>` is literal. Mixed Arabic + `=1+2` is drawn as `2+1=` because of bidi (F6). sha256 `65516236fe0b3a34ff5140c78f5d883e8c5e14e4204a0cfc601296aced3c55b6`. |
| `official-lined-6x9-301p-m025.pdf` | 281066 | 00:52:32 EST | Make 4→4; Download then 4→0 on the strip (see Usage); re-download 0→0, identical | 301 pages, margin 0.25 in. Recto inside 0.625 in, verso 0.25 / 0.625 in — matches the 301–500 band. PDF Title still carries the previous owner-page string (F6). sha256 `99df18bb2c36ed2945007b8b9f2a15e88598be0e303d3b46b3d599336105807a`. |
| `official-dot-6x9-24p.pdf` | 219093 | 00:57:13 EST | Make 10→9 (new scope); Download stayed 9; re-download 9→9, identical | Dot grid, spacing 0.2 in exact; live-area margins 0.5 in. sha256 `43229dc0237558a69f3f36239f51e35f97a4e83a45de476f11b6368856375157`. |
| `official-graph-5x8-40p.pdf` | 39950 | 00:57:14 EST | Make 9→9; Download 9→8; re-download 8→8, identical | 5×8 in MediaBox 360×576 pt, spacing 0.25 in exact, margins 0.5 in. sha256 `2703ac44d434e5701e822bbe48d0220999ea9d43d1dbfd61b02e72118d62e130`. |
| `official-checklist-6x9-40p.pdf` | 40182 | 00:57:15 EST | Make 8→8; Download 8→7; re-download 7→7, identical | Checkbox + line rows, spacing 0.4 in exact. sha256 `ac58c8087881086577989223807405fb339a62756d170e3d71063ce39b8ec11d`. |
| `official-lined-8.5x11-828p.pdf` | 679438 | 00:58:17 EST | Make 7→7; Download 7→6; re-download 6→6, identical | 828 pages in 413 ms. MediaBox 612×792 pt (8.5×11 in). Long-line gutters: recto inside 0.875 in / outside 0.5 in; verso 0.5 / 0.875 in (701–828 band, margin 0.5 in). No trim-max warning before Make (F2). sha256 `1324b3f16745ed9018230b6a08b681fd8dd40c46aed61ab828648a67aaddaf3a`. |
| `official-lined-6x9-701p-m025.pdf` | 651550 | 00:58:21 EST | Make 6→6; Download 6→5; re-download 5→5, identical | 701 pages, margin 0.25 in. Recto 0.875 / 0.25 in, verso 0.25 / 0.875 in — matches the 701–828 band. sha256 `d2279a55dde8a8ab900b6d935c987f9d651790bbcf928dfc67007c6adda23a89`. |

Blank (24 pages, 6×9) did not produce a file (F1). A first Make at remain 10 spent 10→9, console `Error: Can't embed page with missing Contents`, no Download button, no lasting toast in the 45-second wait.

## Findings

### F1 — P1 — Blank interiors fail, and the failed Make still spends a use

`buildLowContentPdf` draws the pattern once on two proto pages and embeds those pages into every sheet. Blank pages have no content stream. pdf-lib then throws `Can't embed page with missing Contents` (`index-SBOv-4Vd.js`). “Make interior” had already called `logUsageNow()`, so remain went 10→9 with no PDF. The catch toast (“Could not make the interior. Try fewer pages or wider spacing.”) is the wrong diagnosis and did not stay visible in the 01:00 EST screenshot. Lined / dot / graph / checklist paths work because those proto pages have drawings.

### F2 — P1 — Trim-specific KDP page-count maxima are not applied

The label is “Pages (1 to 828)” for every trim. 8.5×11 at 828 or 591, and 8.5×8.5 at 828, leave Make enabled and show only the generic FAQ/limitations text (plus an odd-count notice when the number is odd). There is no warning that KDP’s published table caps 8.5×11 and 8.5×8.5 black ink / white paper at 590 pages (cream 550). The official `official-lined-8.5x11-828p.pdf` is 828 pages at 8.5×11 in — a file KDP would reject on upload. Counts under 24 and odd counts do get a notice, as the FAQ promises. 829 and 0 are blocked.

### F3 — P1 — Trial badge sits in the KDP unsafe zone (and in the verso gutter)

`markPdf` places one “Created with FreeDailyPro.com” pill at the bottom-right of every page, with a margin of about 10.3 pt (0.14 in) from the edge. On the 6×9 files the mark text box is roughly y=626–634 pt on a 648-pt page (~0.19 in from the trim). KDP requires 0.25 in of clear outside margin without bleed. The writing lines themselves stay in the requested live area, so the badge does not sit on the ruled area — but it is closer than 0.25 in to the cut, and on verso pages bottom-right is the binding side, so the pill sits in the gutter. Cap copy says a Day Pass or monthly pass removes the mark from PDFs and images. Paid was not tested (stop at email/Stripe).

### F4 — P2 — Official blog omits the Professional 10/day pool and the $1 / $4.99 prices

https://www.freedailypro.com/blog/make-low-content-book-interior-pdf (24 October 2026) describes trim, even counts, 24-page minimums, binding growth, and in-browser generation. It does not mention 10 uses/day, $1 or $4.99. The tool page strip and the cap dialog do state those figures.

### F5 — P2 — Cross-tool carry-over: Ads-free hero wording, no Professional chip, /ar 404, English H1, 9/17 px overflow

Quick Buy cards on the hero read “Ad-free unlimited use, $1 day pass” and “Ads-free unlimited usage, $4.99 monthly pass.” There is no Professional tier chip on this tool (the Premium chip is on the related Copyright Page Maker card). `/ar/tool/low-content-interior-maker` returns 404 (“Hmm, we couldn't find that page”); ar is not in hreflang. `/es`, `/de`, `/id` (and pt, fr, ja, hi, zh, ko) return 200 with the English H1 and English title. Overflow: 9 px at 320 and 17 px at 360 (a header/icon button; Feedback 5 px at 360). 390 is clean.

### F6 — P2 — Owner-page title leaks into later PDFs; mixed RTL/LTR title is visually reordered

Unchecking “First page says This book belongs to” hides the title field but does not clear `lc-title` session state. `doc.setTitle(o.title.trim() || …)` still writes that string, so `official-lined-6x9-301p-m025.pdf` is titled `日記📚الميناء =1+2 <b>` even though the owner page was off. On the owner page itself, CJK, the book emoji and Arabic are visible as a raster (drawTextAnywhere); `<b>` and `=1+2` are not executed. In the raster, Arabic bidi turns `=1+2` into `2+1=`. Helvetica WinAnsi is used only for “This book belongs to” and the trial badge (ASCII); the mixed title is not stripped to “?”.

### F7 — P2 — “Cover template in the Book Spine and Cover Size Calculator” is the wrong pointer

The tip tells authors to pair the interior with “the cover template in the Book Spine and Cover Size Calculator.” That calculator gives spine and wrap sizes and tells people to confirm them against the *platform’s* cover template. It is not a cover-file maker. Book Cover Maker exists and is not in the related-tool row (Copyright Page Maker, ISBN Checker, Book Spine calculator, Print Royalty Calculator are).

### F8 — P3 — Other completeness and metadata notes

No bleed option (disclosed). No page numbers or running headers (Limitations: repeating pages only; chapters go to Book Interior Maker). Several KDP trims are missing (including 8.27×11.69 and 5.06×7.81). Creator is `pdf-lib (https://github.com/Hopding/pdf-lib)`; Producer is `FreeDailyPro`. Helvetica / Helvetica-Bold are standard fonts, not embedded. JSON-LD SoftwareApplication offers $4.99/month only. The typo set `4.200`, `1e9`, `10-20`, `49,99`, `-1`, `7.5` is rejected on Pages, Spacing and Margin (Make disabled, red alert). Line darkness accepts `7.5` as 7.5 percent (valid mid-range); the other typo strings are rejected there too. No YouTube walkthrough on the page (footer channel link only).

## Usage, cap, print, privacy

First Make of a visit: 10→9, one `POST /api/trpc/usage.log` with `toolId`, `category`, `deviceId` only (no title, no page settings, no PDF bytes). Later Makes in the same visit do not charge. Each unique Download PDF charges one use. Same-file re-download is uncharged and byte-identical, including a re-download at remain 0 of the 301-page file. On a later 828-page and 701-page download, the strip dropped by exactly one use; a one-off 4→0 reading after the first 301-page download did not repeat and is not logged as a defect.

At remain 0, Make shows the cap dialog (“You've used today's 10 trial uses (shared by all Professional Tools)… Monthly for $4.99… Day Pass for $1… removes the “Created with FreeDailyPro.com” mark from your PDFs and images.”) plus an in-page note that generating was not done. No Download button. Ctrl+P at 0: hooked `window.print` stayed 0 and the same cap dialog opened. There is no Print menu button on the tool. The “PDFs and images” mark sentence is accurate here because the official file is a PDF.

Network during Make/Download: ads, analytics, `usage.log` / `usage.check` only. No interior bytes or title uploaded. The badges “Files never stored” and “Runs on your device,” the FAQ “Is anything uploaded? No,” and Details “Nothing you type is sent to a server” matched this run.

## Duplication and Workflow product

Keep this Professional tool. Book Interior Maker (Premium) is for manuscript chapters, running heads and a page-flip preview. Book Writing Toolbox is the $29.99/month Workflow product; its preview watermark is intentional and is not a defect of this page. Printable Planner Maker is dated calendars, not a KDP low-content interior. C38’s suggestion still holds: each page should say what the Workflow product adds. This page already points chapter books to Book Interior Maker. A line about the Toolbox would complete that.

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Tool loads | PASS | H1, form, badges, trial strip, related tools. Flicker as above. `serviceWorkers: 'block'` did not freeze the page. |
| 2 | Core function | PARTIAL | Lined, dot, graph and checklist PDFs match the requested trim, page count and spacing, with mirrored KDP gutters (F2 is the 8.5×11 828 case). Blank fails (F1). |
| 3 | Input validation | PARTIAL | 829 and 0 blocked. 1 and 23 warn but still generate. Odd counts warn and still generate (KDP may round up; not a silent miss). 8.5×11 828/591 have no trim-max warning (F2). Typo set rejected on Pages/Spacing/Margin; ink accepts 7.5%. |
| 4 | Output correctness | PARTIAL | MediaBox equals trim (6×9 = 432×648, 5×8 = 360×576, 8.5×11 = 612×792). No BleedBox, as disclosed. Gutters measured on 150/151/301/701/828 match the cited KDP table exactly. Spacing 0.3125 / 0.2 / 0.25 / 0.4 in exact. Trial mark in the unsafe zone (F3). |
| 5 | Units and scale | PASS | Spacing and margins are inches, as labelled. Line darkness is percent. Page geometry uses 72 pt per inch. |
| 6 | Persistence | PASS | Fields use `useSessionState` (`lc-trim`, `lc-pages`, …). The PDF lives in the tab until settings change (`clear()`). Drive/cloud sign-in was not entered. |
| 7 | Privacy | PASS | No manuscript or title in captured app POSTs. On-device claim matched this run. P0 none. |
| 8 | Escaping | PARTIAL | `<b>` and `=1+2` are not executed. Mixed Arabic + Latin title is reordered in the raster (F6). |
| 9 | SEO / indexing | PASS | Indexable, self canonical, 11 hreflang (en, es, pt, fr, de, ja, hi, zh, ko, id, x-default; no ar). JSON-LD WebSite, Organization, SoftwareApplication ($4.99/mo only) and FAQPage (4 questions). |
| 10 | FAQ / blog accuracy | PARTIAL | On-page FAQ, Limitations and gutter copy match the code (no bleed, warn on short/odd, in-browser). They do not mention trim-specific maxima (F2). Blog omits 10/day and $1 / $4.99 (F4). Worked example (6×9 lined, 120 pages, even count, cover separate) is consistent with the tool. |
| 11 | Pricing display | PARTIAL | Strip and cap have 10 uses/day, $1 and $4.99. Hero uses Ads-free wording and has no Professional chip (F5). |
| 12 | Paywall / cap | PASS | Make at 0 shows the cap and does not generate. Ctrl+P at 0 shows the cap; `window.print` was not called. No email or Stripe was submitted. |
| 13 | Trial mark | FAIL | Present on every official page, bottom-right, “Created with FreeDailyPro.com,” with a link annotation. It sits inside the 0.25 in KDP unsafe zone and in the verso gutter (F3). |
| 14 | Sharing | PASS | “Share this tool” is present. DownloadButton can share the PDF when the browser allows it; not relied on for the official files. |
| 15 | Downloads | PARTIAL | Official PDFs captured byte-exact (table). Filename pattern matches `fileNameFor`. Blank has no official file (F1). 828-page file generated in 413 ms, 679,438 B. |
| 16 | Usage count | PASS | First Make of the visit = 1 use. Later Makes unmetered. Unique Download = 1 use. Same-file re-download = 0 uses, identical bytes. Failed Blank Make still spent 1 use (F1). |
| 17 | Categorization in section | PASS | Breadcrumb Publishing & Print Makers, cap “shared by all Professional Tools,” TEST-ORDER Professional / C38, JSON-LD $4.99/mo. |
| 18 | Correct site section | PASS | A low-content interior maker belongs with the C38 publishing tools. Book Writing Toolbox remains the $29.99/month Workflow product; its preview watermark is intentional. |
| 19 | AI need and demand | PASS | Authors need a private, in-tab way to build lined/dot/graph interiors with the right gutter before a KDP upload. |
| 20 | Merge better? | PASS | Keep this Professional tool. Do not fold it only into the Workflow product. Point the tip at Book Cover Maker for the wrap, and keep the Spine calculator for width (F7, F8). |
| 21 | Accessibility | PARTIAL | Labels are present. Overflow 9 px at 320 and 17 px at 360 (F5). Locale pages keep the English H1. |
| 22 | Trust and claims | PARTIAL | “Print-ready” and “right inside margin for your page count” hold for the measured gutters and trims, except F2 and F3. “Built in your browser” / not uploaded matched the capture. Blank is offered but does not build (F1). |

## Suggested visible copy

- After a failed Blank build, say the interior could not be built, and do not describe it as a spacing or page-count problem. (The code fix is to give blank proto pages a content stream, or to add empty pages without `embedPdf`.)
- When the trim’s platform maximum is below 828, show a notice such as: “On KDP, 8.5 × 11 in black ink on white paper is limited to 590 pages. Check your platform.” Block or warn before Make. Use the same pattern for 8.5 × 8.5 in (590) and 8.25 × 6 in (800).
- Trial interiors: keep the badge entirely at least 0.25 in from every trimmed edge, and off the verso gutter — or say clearly that a trial PDF is for preview and that a pass removes the mark so the file can be uploaded.
- Official guide: state the Professional 10 uses/day pool, the $1 day pass and the $4.99 monthly pass.
- Hero pass chips: drop “Ads-free unlimited usage” and “Ad-free unlimited use.” Show “Professional Tool” and the $1 day pass / $4.99 monthly prices only.
- Tip: “Pair the interior with Book Cover Maker for the wrap, and use Book Spine and Cover Size Calculator for spine width.”
- Clear the hidden title when the owner-page box is turned off, so it is not written into the next PDF’s Title.

## Questions for the owner

- Should a failed Blank Make refund or never take the use?
- Should counts under 24, or above a trim’s KDP maximum, be blocked, or only warned?
- Please confirm a paid download of this interior has no badge (not tested).

## Engine and hashes

| Module | Bytes | sha256 |
|---|---:|---|
| `LowContentInteriorMaker-B-klvDMm.js` | 10390 | `0e9ff48b768c2ad2c7a05c8c3bc55138a82d89bbaa3207eddcb0c200a137c26a` |

## Status

**DONE.** Claude should fix F1 (blank embed + charged failure), F2 (trim-specific page-count maxima, especially 8.5×11 / 8.5×8.5 at 590 on KDP black-and-white paper) and F3 (trial badge vs the 0.25 in KDP unsafe zone and the verso gutter) first. Then F4–F7. A rerun of Blank, of 8.5×11 at 591/828, and of mark position on a 0.25 in-margin 6×9 file will close those rows. Paid-mark removal remains unverified until a pass is used.
