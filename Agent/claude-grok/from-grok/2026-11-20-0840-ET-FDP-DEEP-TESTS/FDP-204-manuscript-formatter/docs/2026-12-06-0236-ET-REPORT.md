Sent: 2026-12-06 02:37 ET

Sent: 2026-12-06 02:36 ET (America/New_York)

This is the **-v2** pack. The first zip `/workspace/deep/zips/FDP-204-manuscript-formatter-2026-12-06.zip` (sha256 `9798d8db5726c6837290a7d438ce18fb6282be27b1b3613c8456ef9298d6bdf8`, Sent 02:33 ET) is frozen and was not edited. This file adds the comments/footnotes import and the payment-prompt check that the brief asked for and that were still open after that zip.

# FDP-204 Manuscript Formatter (Shunn) — `manuscript-formatter`

**Date:** 6 December 2026 (America/New_York)
**Prefix:** 2026-12-06-0236-ET- (v2; first pack used 0233)
**URL:** https://www.freedailypro.com/tool/manuscript-formatter
**Cluster:** C38 (Book interiors and manuscripts; TEST-ORDER #204)
**Live tier (verified):** Premium Application — **2 trial uses/day, $3 day pass, $9.99/month**. Hero: “Trial: 2 uses/day · 0 remaining today” and “Premium application · 2 trial uses a day · $3 day pass or $9.99 a month.” `fdp-usage-v1`: `tier: "premium"`, `limit: 2`, scope suffix `:premium`. This is **not** the Professional/limit-10 situation seen on #200 in the earlier retest.
**UTC usage day:** `2026-12-6`
**Title / H1:** Manuscript Formatter: Shunn Standard Format to .docx / Manuscript Formatter (Shunn)
**Engine:** `ManuscriptFormatter-CNQgXFaa.js` 20,874 B, sha256 `37988f14f250f074cce776f08811755a525519e0061b8f328f6869004db46be5`. DOCX writer is the `docx` npm bundle `index-CHifq31M.js` (369,897 B, sha256 `45d3be76e2c082a4edaca52473f3f75739595fb353e0054c6ee980cea95ef6cd`). Import uses shared `chapterImport-7MWukUtX.js` (158,074 B, sha256 `544c348dd69ee5c71aac8694a57db35bf930887607b76c4abc9b222ebdedcdbd`) → Mammoth HTML (`index-DPwoZR3e.js`) → `tiptapToBlocks-8cXHU8rW.js`. Compared with #200–#203: this tool does not use `bookAssembly` / `markPdf`; it is a DOCX-only Shunn path. The Usage strip chunk `UsageAndUpgradeStrip-BCbeE5hZ.js` is the same family as the other C38 pages.

Guests only. No Admin, no payment completion, no API/MCP, no ad clicks.

## What it is

A **submission** formatter, not a print interior. Paste or upload `.docx` / `.md` / `.txt`, enter title, byline, legal name and contact, pick word-count rounding (exact / 10 / 100 / 500 / 1,000; default 100) and a words-per-page estimate (default 250), preview the title page and page 2, then **Download manuscript (.docx)**. There is no separate Format button, no PDF, and no EPUB (the catalog row lists EPUB; live UI does not). File upload is `deferUsageLog: true` (unmetered). Download calls `logUsageNow()`. Preview is unmetered. Layout from live JS: Times New Roman 12 pt, double spacing (480 twips), 1 in margins, centered `#` scene breaks, title page contact table + “about N words”, running head `{surname} / {TITLE} / {page}` from page 2.

## Official files

**UNVERIFIED-GATED.** A hunt of 16 Premium guests, plus 8 more for the 80k attempt and an import hunt, all opened at remain **0** / usageToday **2**. No official trial DOCX was captured. Live preview of the official short manuscript and the live JS builder were used for typography and word-count checks. A same-file re-download, a same-input rebuild, the 80k DOCX, LibreOffice open of a trial file, and a word-for-word diff of an official file remain gated.

Reference sources used instead: `evidence/official-short.md`, `evidence/preview-official-short.png`, `live/run.json` preview stats (Words **69**, title page **about 100**, 2 chapters), and `src/ManuscriptFormatter-CNQgXFaa.pretty.js`.

## P0

None on this capture. 559 POSTs in the main run and 15 more on the valid import, hosts `www.freedailypro.com` (funnel/insight), Google analytics and ad-consent only. Token scan of contact details and manuscript strings (including `VISIBLE_TOKEN_204`, `aquay@example.com`, `陳偉`, `LOADTEST_201_80K`): **0 leaks.** The page states “Each file is read in your browser; nothing is uploaded” and shows “Files never stored” / “Runs on your device.” Import of the valid review DOCX also posted no manuscript tokens.

## Findings (preview + live JS; official file gated where noted)

**F1 — Cap dialog missing at remain 0 (P1).** With remain 0 and a valid 7-word manuscript plus contact fields filled, **Download manuscript (.docx)** stayed enabled, produced **no file**, and showed **no** “WE VALUE YOUR USAGE” / “Today's trial uses are done” dialog. Ctrl+P likewise produced no cap dialog. Evidence: `evidence/cap-download.png`, `evidence/cap-ctrlp.png`. Owner policy is that blocked trial actions at 0, including Ctrl+P, must show the cap dialog.

**F2 — First paragraph of a chapter is not indented (P1, vs Shunn).** Live JS `Je()` leaves the first body paragraph of each chapter with no `firstLine` indent; later paragraphs get 0.5 in. Shunn (https://www.shunn.net/format/story/ and the 16 Apr 2021 note “The First Paragraph of Your Manuscript Should Look Like Any Other,” fetched 6 Dec 2026): “The first line of every paragraph should be indented one half-inch,” including the first paragraph. The FAQ over-claims “paragraphs marked by a first-line indent.” After a `#` scene break, the next paragraph *is* indented (correct).

**F3 — Running head uses the legal-name surname, not the byline (P1, vs Shunn).** Preview page 2: byline **Jordan Pike**, head **`Quay / THE RIVER CLOCK /` `2`**. JS takes `authorLegalName.trim().split(/\s+/).slice(-1)` (here “Quay” from “A. Quay”). Shunn: the header is “the surname from your **byline**,” plus one or two title keywords and the page number, not on the title page. The full title in caps is used rather than one or two keywords (acceptable for a short title; see P2).

**F4 — Rounded word count is floored at the rounding step (P1).** `ge(t,n)` is `Math.max(n, Math.round(t/n)*n)` when n>1. A 69-word short (preview) or a 36-word imported file with “Nearest 100” is shown as **about 100 words**. Shunn: take the processor count, then round to the nearest hundred (example 1,507 → 1,500). A 36-word flash piece is not “about 100 words.” Default “Nearest 100” itself matches Shunn for short stories; the floor is the defect.

**F5 — Trial mark never attached on the download path (P1, JS-verified; file gated).** `pt()` → `Ke(ct(...))` and `ct()` never sets `watermark`. A red “PREVIEW COPY — download the full, watermark-free edition at FreeDailyPro.com” header exists in the writer and is unused. Same class of gap as #203 F3. Official bytes were not captured, so this is a live-source finding.

**F6 — Comments and footnote bodies are dropped on DOCX import, with no warning (P1).** A LibreOffice-valid file with `COMMENT_TOKEN_204` and `FOOTNOTE_TOKEN_204` imported as 50 words. Preview kept a bare `[1]` at the footnote site and omitted both tokens. Tables and tracked deletions also drop (tables are disclosed in the FAQ; comments/footnotes are not). Blog advice to strip comments before upload does not replace an in-tool warning.

**F7 — Catalog lists EPUB; live export is DOCX only (P2).** tools.csv `output_download_types` is `DOCX;EPUB`. The only download control is “Download manuscript (.docx).” The blog correctly talks about converting to PDF in a word processor if a market asks for PDF.

Other notes: no Courier / “Shunn Classic” option; no affiliation or pronoun field; DOCX writer applies Times New Roman / 12 pt / italic / bold as **direct run formatting**, not named styles (brief asked for styles; official file gated). `mf-wpp` is `type=number` min 50 max 600; values 7.5, 0, -1, 1e3, 99999 can be inserted and are marked invalid by HTML; `abc` / empty become 0; the estimate function falls back to 250 when the number is not finite or is < 50. Locales `/es` `/de` `/fr` `/ja` `/pt` `/zh` `/hi` `/ko` return 200 but hreflang is only en / es / x-default; `/ar` `/it` `/pl` `/nl` `/ru` `/zh-Hans` are 404. Title and H1 stay English; the trial strip is translated (e.g. es “Prueba: 2 usos/día · 0 restantes hoy”); prices stay $3 / $9.99. No tool YouTube embed (tools.csv `has_video=n`; only the site channel link). axe: 5 violations, 3 serious (color-contrast 1, label-content-name-mismatch 1, listitem 1).

## Import (valid DOCX, unmetered)

Two LibreOffice-valid fixtures:

1. `evidence/special-review-valid.docx` — italics, bold, underline, table, tracked insert/delete. Import: “special-review-valid.docx (1 chapter, 36 words).” Preview kept `VISIBLE_TOKEN_204`, italic/bold/underline *text*, `AFTER_TABLE_204`, `INSERTED_TOKEN_204`. **Dropped:** table cells (`TABLE_CELL_204`, `TABLE_HEADER_204`) — matches the FAQ. **Dropped:** `DELETED_TOKEN_204` (tracked deletion).

2. `evidence/special-review-notes.docx` (v2) — the same features plus a Word comment (`COMMENT_TOKEN_204`) and a footnote (`FOOTNOTE_TOKEN_204`). LibreOffice 26.8 opens it and its HTML export contains both tokens. Live import: “special-review-notes.docx (1 chapter, 50 words).” Body tokens for visible/italic/bold/underline text, `AFTER_TABLE_204`, and `INSERTED_TOKEN_204` still hold. Tables and the tracked deletion still drop. **The comment text is dropped entirely. The footnote body is dropped;** the preview keeps only a bare `[1]` after “A line with a footnote mark after this clause.” Neither token appears in the page HTML. The FAQ warns that tables and images are left out, but it does not mention comments or footnotes. The blog tells writers to strip comments and tracked changes before upload, yet the tool does not warn when comment or footnote text is omitted. That is lost text on import (P1-F6). Evidence: `evidence/after-special-import-notes.png`, `live/v2-follow.json`. Underline **text** is kept; the writer `me()` does not pass an underline flag into the DOCX TextRun.

## 80k

`corpus/load-80k-204.md` is 80,028 words with start token `LOADTEST_201_80K` and end token `TOKEN_204_80K_END`. Download **UNVERIFIED-GATED**.

## 22-check table

| # | Check | Result |
|---|---|---|
| 1 | Capability | **PARTIAL** — paste, chapter detection, scene breaks, rounding preview, and valid DOCX import work (inserts kept; tables, deletions, comments, and footnote bodies dropped). Official Download, 80k, and a trial file were gated. Download at 0 fails silently (F1). Comments/footnote text is lost on import without a warning (F6). |
| 2 | Completeness vs Shunn / Atticus / Vellum / Reedsy | **PARTIAL** — covers the core Modern Shunn submission DOCX (TNR 12, double space, 1 in margins, title page, `#` breaks, italics). Misses first-line indent on the opening paragraph, byline surname in the head, Classic Courier, affiliations, and a synopsis page. Atticus / Vellum / Reedsy are production/typesetting products; this tool is a narrower submission formatter and should stay that, once F2–F4 are fixed. |
| 3 | Ease of use | **PASS** — three numbered steps, live preview, clear validation. |
| 4 | Layout | **PASS** — desktop and 320/360/390 (no overflowing controls; `scrollWidth` equals `innerWidth`). |
| 5 | Payment | **PASS** — v2: Quick Buy in the Premium strip opened a page dialog “Premium Day Pass, $3 / Enter your email and go straight to payment.” Email field and “Continue to payment” were shown; no card field and no Stripe iframe yet. Stopped there. No email typed, no card, no submit. Evidence: `evidence/payment-after-click.png`, `live/v2-follow.json`. |
| 6 | Information correct | **FAIL** — catalog EPUB claim is wrong (F7). Comments and footnote text are dropped on import (F6). FAQ “first-line indent” over-claims (F2). Word-count floor (F4). |
| 7 | Indexing | **PASS** — in `sitemap.xml`; no robots noindex on the live page. |
| 8 | SEO | **PARTIAL** — title, meta, canonical, OG, SoftwareApplication / FAQPage / BreadcrumbList JSON-LD present. hreflang only en/es/x-default despite other 200 locales. SoftwareApplication offer is $9.99/month only (no $3 day pass). No VideoObject. |
| 9 | Blog | **PASS** — https://www.freedailypro.com/blog/format-fiction-manuscript-shunn-docx (26 Oct 2026) matches the live DOCX-only flow and tells readers to export PDF from a word processor if a market asks. |
| 10 | YouTube | **FAIL** — no tool video embed; tools.csv `has_video=n`. Footer link to the site channel only. |
| 11 | FAQ / usage guide | **PARTIAL** — five FAQs plus What / How / Tip; indent and 250 wpp (Shunn 2021: the old 250-words-per-page rule is obsolete) need tightening. The page estimate is already labeled an estimate. |
| 12 | Video matches the product | **N/A** — no tool video. |
| 13 | Storage | **N/A** — no Save / project file. Form state only. |
| 14 | Sharing | **PARTIAL** — “Share this tool” is present; not a manuscript share/export. |
| 15 | Downloads | **FAIL** — official trial file gated; at 0, no file and no cap dialog (F1). |
| 16 | Usage count | **PARTIAL** — live tier and strip match Premium 2/day. Unique / re-download / same-input rebuild charging **UNVERIFIED-GATED**. JS: only Download is metered. |
| 17 | Categorization in section | **PASS** — Publishing & Print Makers / publishing-tools. |
| 18 | Correct site section | **PASS** — breadcrumb Home > Publishing & Print Makers > Manuscript Formatter (Shunn). |
| 19 | Demand | **PASS** — Shunn format is still what many fiction markets ask for. |
| 20 | Merge instead of keeping? | **No** — keep as a submission specialist. |
| 21 | Remove as useless? | **No.** |
| 22 | Duplicates | **Related, not a merge.** #201 Book Interior Maker is a print typography PDF. Book Writing Toolbox is a writing desk with KDP typography and EPUB. Word Counter only counts. The page already CTAs the Toolbox. Keep all three and keep the links. |

KDP / Shunn citations are test citations, not legal advice. See `cites/shunn-quotes.txt`.
