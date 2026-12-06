Sent: 2026-12-06 04:06 ET

Sent: 2026-12-06 04:06 ET (America/New_York)

# FDP-211 Book Cover Maker — `book-cover-maker`

Live URL: https://www.freedailypro.com/tool/book-cover-maker
Category: Publishing & Print Makers, C39. Premium Application, 2 trial uses/day, $3 Day Pass, $9.99 monthly.
Test window: 6 Dec 2026, about 03:59–04:06 ET (America/New_York). Box clock is UTC; prefixes use TZ=America/New_York.
Guest only. No Admin, no payment completion, no API/MCP, no ad clicks. Owner name is not in this pack.

## What it is

A full-wrap paperback cover designer. You pick a platform, paper, trim and page count; the tool sizes the wrap the same way as #207 Book Spine and Cover Size Calculator (shared `bookSpine` / `coverTemplate` chunks, hash-identical). You then set title, author, blurb, colours, optional front art and spine logo, and a white barcode box, and export a 300 dpi full-wrap PDF or PNG, a trim-only front PNG, or a ZIP with all of those plus `cover-sizes.txt`. A book-project bar, brand bar and profile bar sit above the form.

UI chunk `BookCoverMaker-CJOH2unw.js` sha256 `e55999fc250964ae8b345cf9930063c62ab39b96ca01c725ba1411e54051e519`. Canvas `coverCanvas-fKuAtITl.js` sha256 `8ad444d64c0436f6ec15d2e5cb1000dbbe2b22a91a6fd6c8960d8a7f36333c86`. Shared `bookSpine-iDPjY9gU.js` sha256 `21c05b4f083bae989913806565bf485fd1944f66ab4567ecf7de3c7edf678be4` (identical to #206 / #207). Shared `coverTemplate-BKvYigpK.js` sha256 `3524aede1a40f2e17fafa88eddeb8eeeb145935c36147b35f846429226421ba8` (identical to #207).

Official KDP help, English, fetched 6 Dec 2026:
- [Create a Paperback Cover](https://kdp.amazon.com/en_US/help/topic/G201953020) (`cites/kdp-G201953020-live.html` and the #207 extract)
- [Paperback Submission Guidelines](https://kdp.amazon.com/en_US/help/topic/G201857950) (per-trim maxima; cite from #207)
- Cover Creator / spine-text 80-page note: [Cover Creator](https://kdp.amazon.com/en_US/help/topic/G201113520)

Lulu official spine, unchanged from #207: `(pages/444)+0.06` at https://help.api.lulu.com/en/support/solutions/articles/64000254616-how-is-spine-width-calculated-

## Verdict

The KDP wrap arithmetic is current and consistent with #207. Live default (KDP, 6×9, 200 pages, white 0.002252, 0.125 in bleed) shows **Full cover 12.700 x 9.250 in · Spine 0.450 in · 3811 x 2775 px at 300 dpi**. The same book at 300 pages shows **12.926 x 9.250 · Spine 0.676 · 3878 x 2775**, matching #207 (internal 0.6756 / 12.9256). Paper factors match live G201953020: white 0.002252, cream 0.0025, standard color 0.002252, premium color 0.002347. The barcode box is 2 × 1.2 in, inset 0.25 in from the back-cover trim, lower right. Bleed and the 0.25 in safe area are drawn as guides.

Three P1 issues can still produce a wrap a platform would reject, or a file that looks print-ready when it is not: (1) the shared ToolPage trial mark sits about **0.069 in inside the front-cover trim** (inside KDP’s 0.25 in unsafe zone), and KDP’s pre-publication checklist also says to remove software references; (2) the Lulu preset still uses the KDP white factor and allowance 0 — live 300-page 6×9 Lulu is **0.676 / 12.926**, against official Lulu **0.736 / 12.986**; (3) there is still no per-trim KDP maximum — 672 pages at 8.5×11 white produced a wrap and no “cannot be printed” warning, while live G201857950 caps that trim at 590.

No confirmed P0. Official PDF / PNG / ZIP were **UNVERIFIED-GATED** (the five usage hunts all opened at 0; a later `/fr` product window briefly showed 2 remaining, and the immediate follow-up opened at 0, so no official file was taken). Export quality below is from source: MediaBox is `coverWidthIn×72` by `coverHeightIn×72` pt (correct page box); the page is a 300 dpi RGB JPEG at quality 0.95, with no CMYK and no fonts to embed (text is rasterised). Front PNG is trim-only, no bleed, which matches the button label (6×9 → 1800×2700).

The $9.99 / $3 Premium price is justifiable as a correctly sized typographic wrap builder with art, barcode box and 300 dpi exports — deeper than #207 — but it is not a substitute for KDP Cover Creator / Cover Studio, Canva or BookBrush (templates, stock, account ISBN, and in Canva’s paid tier a CMYK print PDF). The P1 trial-mark and Lulu issues undercut a “print-ready” claim until they are fixed.

## GATED trial pool

Premium scope uses a `:premium` suffix. UTC usage day `2026-12-6`. Limit 2.

| Context | deviceId | remain UI | usageToday | allowed | evidence |
|---|---|---:|---:|---|---|
| desktop-1 Chromium | `4e5eca62-2694-4696-a4e9-8285602e83fe` (scope `:premium`) | 0 | 2 | false | strip “Trial: 2 uses/day · 0 remaining today”; `usage.check` 200 `{"allowed":false,"usageToday":2,"limit":2,"isPro":false,"isAdmin":false,"tier":"premium"}` (batched `auth.me,usage.check,usage.check,admin.access`; the test did not call an admin API). Full wrap PDF at 0 opened the cap: “downloading needs a pass. You've used today's 2 Premium trial uses”. No `usage.log`. |
| Firefox product check | `ad0b36eb-5b58-4430-a794-46d7d329a405` | 0 | 2 | false | same Premium body; default facts 12.700 / 0.450 / 3811×2775 |
| hunt-3 / hunt-4 / hunt-5 | `c353f660-…`, `2ea7eb03-…`, `1a333f9b-…` | 0 | 2 | false | 5-hunt cap reached; no remain ≥ 1 in the hunt windows |
| locale-fr (product check, not a sixth hunt) | `66b2b229-2e30-422b-b02a-6885cac1322e` | **2** | 0 | true | Organically 2 remaining. The window was closed after the locale screenshot, before a download. Immediate follow-up on `/fr` opened at 0 (`6768dffc-9191-41b0-bef4-9992a9cccdf5`); no further hunt. Official files therefore UNVERIFIED-GATED. |
| other locales / mobile | new ids | 0 | 2 | false | `/ar` was 404 (no usage record) |

2→1 charging, same-visit unmetered extra downloads, and same-file re-download: **UNVERIFIED-GATED**. Download after a first export in the same visit is the intended unmetered path and is not raised as a finding. Save book project at 0 was unmetered (see below). Ctrl+P at 0 did not open the cap.

## Wrap results vs live KDP and #207

| Case | Expected | Tool / engine / live UI |
|---|---|---|
| Factors (G201953020, 6 Dec 2026) | White 0.002252; cream 0.0025; standard color 0.002252; premium color 0.002347 | **MATCH** (the brief’s “color 0.002347” is premium color; standard color is 0.002252, and the tool distinguishes both) |
| Bleed / wrap formula | 0.125 in; width = 2×trim + spine + 2×bleed; height = trim + 2×bleed | **MATCH** |
| Default 200 pp 6×9 white | Spine 0.4504 → display 0.450; wrap 12.7004×9.25; px 3811×2775 | **MATCH** live facts |
| 300 pp 6×9 white vs #207 | 0.6756 / 12.9256×9.25 / 3878×2775; display 0.676 / 12.926 | **MATCH** live UI |
| Lulu 300 pp 6×9 | Official `(300/444)+0.06` = **0.7357** ≈ 0.736; wrap 12.9857 | Live UI still **0.676 / 12.926** — **FAIL** (same P1 as #207) |
| 78 / 79 pp white, spine text | G201953020: “at least 79” and also “more than 79”; Cover Creator 80. Tool warns `pages < 79` | 78: “Under 79 pages…” **MATCH** the warning. 79: warning silent; spine 0.178 in, text already left off by the 0.25 in floor. Odd-page and narrow-spine notes still show |
| 672 pp at 8.5×11 white | Live G201857950 max **590** for that trim | Wrap 18.763×11.250, spine 1.513, **no** cannot-be-printed warning — **FAIL** |
| Barcode box | 2 × 1.2 in, lower right of the back, 0.25 in from trim | Engine **MATCH** (`x=3.875, y=7.675` on a 6×9 default back) |
| Trial mark (9.25 in-tall wrap) | Must not sit inside trim/safe in a misleading way | Code-level: badge margin 14 pt ≈ 0.194 in, **0.069 in inside front trim**, inside the 0.25 in unsafe zone. Official PDF UNVERIFIED-GATED. Same `ea()` geometry as #200 / #207 |
| Sibling spine blog, 220 pp 5.5×8.5 premium color | 220 × 0.002347 = 0.516 in; wrap 11.766 × 8.75; 3530×2625 | **MATCH** `/blog/calculate-book-spine-and-wrap-cover-size`. 60 pp standard color “near 0.135 in” also **MATCH** (60 × 0.002252). The post does not link this tool |
| PDF page box / colour / fonts | Single-page PDF, 300 dpi, KDP “images should be in CMYK”, “embed fonts”, no software references | Source: MediaBox = inches×72 (correct size). RGB JPEG 0.95, no fonts (raster). Trial mark added by `downloadBlob`. Official file UNVERIFIED-GATED |

## Typo set, uploads, charging, privacy

Pages use `Math.max(1, Math.round(num(v, 1)))` with `parseFloat`, so typo strings are coerced rather than rejected:

| Input | Pages shown | What happened |
|---|---|---|
| `4.200` | 4 | Computed a 4-page wrap and the “at least 24 pages” warning |
| `1e9` | 1000000000 | Facts blank (“above 2000 is not supported”) |
| `10-20` | 10 | 10-page wrap + minimum warning |
| `49,99` | 49 | Comma not treated as a decimal; odd-page warning |
| `-1` | 1 | Clamped to 1 + minimum warning |
| `7.5` | 8 | Rounded + minimum warning |
| `0` | 1 | Clamped to 1 |

Trim width: `4.200` → 4.2 (accepted); `7.5` → 7.5 (a real trim, accepted); `10-20` → 10 (out of the usual 2–14 in range once facts run); `49,99` → 49, facts blank; `-1` stays −1, facts blank; `1e9` stays 1000000000, facts blank.

Uploads stay on the device (`FileReader` data URL, 25 MB cap, `image/png|jpeg|webp` only). HEIC is rejected with “Use a PNG, JPG or WebP picture.” A transparent PNG was accepted. An 8×8 px PNG was accepted with **no** low-resolution warning (an earlier body-text match on “300 dpi” in the facts line was a false positive). Long titles still laid out; a CJK + RTL + emoji title rendered on the canvas without a crash.

Full wrap PDF at 0 remaining opened the cap (intended). Save book project at 0 downloaded `official/book.book.json` (426 bytes, sha256 `5870d5619924e256cf3f49067669e6435791b67848c292ef3b674973e81f6d76`) with title Harbor Falls, pages 200, platform kdp, `coverWrap: null`, `savedAt` 2026-12-06T09:04:16.144Z = **04:04 ET**. No cap. The Cover Maker `read()` hook does not write `coverWrap`, even though `bookProject.ts` describes that field as the handoff into this tool. Ctrl+P at 0: `window.print` was not called and the cap did not open (ToolPage has no KeyP hook).

Privacy: 0 POSTs contained the title, author, or image bytes. FAQ “Are my pictures uploaded? No.” matches what was observed.

## SEO, blog, locales, YouTube, mobile, competitors

Title: “Book Cover Maker - Full Wrap with Spine and Bleed | FreeDailyPro”. H1: “Book Cover Maker: Full Paperback Wrap with Spine, Bleed and Barcode Area”. JSON-LD: WebSite, Organization, SoftwareApplication, FAQPage, BreadcrumbList. Offer is **$9.99/month only**. Five FAQ entries match the on-page Common questions and are accurate (spine shared with the calculator; spine text left off under the minimum or under 0.25 in; PDF is the usual upload; white barcode box; pictures stay on the device). tools.csv `has_blog_post` is `n`; the tool page has no `/blog/` links. The sibling spine post exists and its numeric example MATCHES, but it points only at #207.

`/es` and `/fr` return 200, set `lang`, keep an English H1 and English tool body, and still show 12.700 / 0.450. `/ar` is 404. YouTube: footer `@freedailypro` only (tools.csv `has_video` `n`). Mobile overflow: 320 = 9 px / 1; 360 = 17 px / 3 (Feedback button); 390 = 0. axe desktop and 390: 0 violations.

Competitors, live-verified from public help on 6 Dec 2026: KDP Cover Creator / Cover Studio size the spine from the processed interior, ship templates and a stock library, place the account ISBN, and (Cover Creator) drop spine text below 80 pages or under 7 pt. Canva can build a wrap if the author types the full size; its no-cost export is RGB, and a 2026 wrap test found the default PNG far below 300 dpi. BookBrush calculates spine, bleed and a barcode clearance from trim, paper and page count. This tool’s advantage is on-device art, the same KDP numbers as #207, visible guides, and a 300 dpi single-page PDF/PNG/ZIP without an account. It does not replace those products.

Keep #211 separate from #207 (calculator vs designer). No other paperback cover designer is in the catalog (`cover-letter-maker` is a different product). Keep the C39 ladder with #206–#210.

## 22-check table

| # | Check | Result |
|---|---|---|
| 1 | Load / desktop | PASS |
| 2 | Core accuracy vs live KDP help | PARTIAL (factors, default and 300-page wrap MATCH #207; Lulu and per-trim maxima P1) |
| 3 | Inputs / typo set | PARTIAL (pages and some trim strings silently coerced) |
| 4 | Output quality | PARTIAL (size math and 300 dpi are right in source; trial mark inside trim P1; RGB JPEG, no official file) |
| 5 | Charging (one use per visit) | PARTIAL (PDF at 0 capped, no usage.log; 2→1 UNVERIFIED-GATED; Save unmetered at 0) |
| 6 | Cap at 0 including Ctrl+P | FAIL (Download caps; Save and Ctrl+P do not) |
| 7 | Privacy | PASS |
| 8 | Blog / FAQ examples | PARTIAL (on-page FAQ accurate; no dedicated post; sibling spine-blog 220-page example MATCHES and is not linked) |
| 9 | SEO / JSON-LD | PARTIAL (solid types and FAQ; Offer is $9.99/month only) |
| 10 | YouTube | FAIL |
| 11 | Mobile 320 / 360 / 390 | PARTIAL (390 clean; 320/360 slight overflow) |
| 12 | Ads | N/A (not clicked) |
| 13 | Locales | PARTIAL (`es`/`fr` lang set, English body; `/ar` 404) |
| 14 | Auth walls | N/A |
| 15 | Pricing copy | PARTIAL (strip and cap dialog have 2/day, $3, $9.99; no cover blog; JSON-LD monthly only) |
| 16 | Accessibility | PASS (axe desktop and 390 clean) |
| 17 | Performance | PASS |
| 18 | Console / stability | PASS |
| 19 | Network-independence claims | N/A |
| 20 | Duplication with #207 / other cover tools | PASS — keep separate from the spine calculator; no second cover designer in the catalog |
| 21 | Related C39 tools | PASS — keep the ladder |
| 22 | Completeness vs KDP Cover Creator, Canva, BookBrush; Premium price | PARTIAL — depth supports a Premium price as a sized typographic wrap builder, not as a replacement for those products; P1s undercut a print-ready claim |

## Status

DONE. Pack: `/workspace/deep/zips/FDP-211-book-cover-maker-2026-12-06.zip`.

CLAUDE MUST: move the trial mark fully out of the trim/safe area (bleed only, or omit it on the print PDF) so a KDP upload is not carrying a credit inside the front; fix the Lulu preset to the official `(pages/444)+0.06` formula; warn when the page count is above the per-trim KDP maximum (590 at 8.5×11 and 8.5×8.5 white, G201857950). Then consider a low-res art warning, a clearer RGB/CMYK note, stricter typo rejection, writing `coverWrap` into the book project on Save, a dedicated or linked blog that states 2/day and $3 / $9.99, and a YouTube walkthrough.
