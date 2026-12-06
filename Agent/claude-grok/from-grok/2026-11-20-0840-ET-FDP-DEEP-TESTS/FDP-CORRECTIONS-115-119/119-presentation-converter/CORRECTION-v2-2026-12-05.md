Sent: 2026-12-05 23:53 ET

Sent: 2026-12-05 23:51 ET

# FDP-119 Presentation Converter — correction v2 (F1, and related status)

This **v2** supersedes the sent report in `FDP-119-presentation-converter-2026-11-30.zip` on **F1 (metadata)** and records the 2026-11-30 retest of **F2 (hidden objects)** and the 5 December 2026 owner decisions that touch this tool. **The sent zip is unchanged.**

**F1 is a partial fix, not a close.** F2 P0 still reproduces on the official `.pptx → .ppt` download and must stay open.

## What changed

### F1 metadata — partial, not closed

Source canaries in `P01-privacy.pptx` `docProps/core.xml`: Title `SECRET-DOCTITLE`, Subject `SECRET-SUBJECT`, Creator `SECRET-AUTHOR`, Keywords `SECRET-KEYWORDS` (plus comments, lastModifiedBy, category).

**Browser PowerPoint to PDF route** (`/tool/powerpoint-to-pdf`, sibling raster path; official Download 2026-11-30 19:18 ET): Author, Subject and Keywords are **stripped**. Title **remains** `SECRET-DOCTITLE`. Creator and Producer are **FreeDailyPro**, no longer LibreOffice. Same metadata on the in-page preview blob. This is the partial fix named in the 2026-11-30 clarification.

**This tool’s server route — not closed.** Saved official / server PDFs from the morning of 2026-11-30 (09:03 ET) still carry the full SECRET Title, Author, Subject and Keywords, Creator Impress / XMP Creator `SECRET-AUTHOR`, Producer `LibreOffice 25.2.3.2 (X86_64) / LibreOffice Community`. An official `#119` PDF after convert was **not re-downloaded** that evening (fresh profiles at 10/10). That re-download is still a **rerun**. Until a new official server PDF is captured, F1 stays open as a partial: the sibling browser path improved; the server path is only known from the earlier files.

**Official `.pptx → .ppt` then a local LibreOffice PDF** of that `.ppt` still shows all three SECRET author fields plus Title, and Producer LibreOffice 25.2.3.2.

On 2026-12-05 a read-only load of this page and of PowerPoint to PDF (no Convert, no Download) showed `pdfMetadata-CcxIhQF2.js` still setting Title from the document title (fallback permitted), Author only when it is not a generic placeholder, and Producer/Creator to `FreeDailyPro`. It does not clear Title, and it does not set a visitor-local CreationDate.

### F2 hidden objects — P0 still open on `.pptx → .ppt`

Do **not** close F2. The official download `item1-conv-pptx-to-ppt-P01-privacy.ppt` (553,472 B, 1 use) rendered with LibreOffice 25.2.3.2 still draws **`SECRET-HIDDEN-GROUP text` on slide 4**. Hidden shape, hidden picture and off-slide text were not drawn in that render. Hidden slide 3 stayed out (3 pages). Official `.ppt` / `.odp` **input** conversions were gated at 10/10; first-slide previews only, so hidden-group on those routes is still **not sure** (rerun).

### Owner decisions that apply here

1. **A PDF should print the visitor’s local date, not UTC.** The 2026-11-30 browser official PDF stores `CreationDate` / `ModDate` as `2026:12:01 00:18:49Z`. The visitor timezone was America/New_York, 19:18 ET on 30 November — the UTC stamp is already the next calendar date. `pdfinfo` prints that as “Mon Nov 30 19:18:49 2026 EST” only because the viewer converts it. The 5 December 2026 decision is that the file should print the visitor’s local date. The current `pdfMetadata` helper still does not set a local CreationDate (read-only, 2026-12-05). Morning server PDFs used `2026:11:30 14:03:02Z` (09:03 ET; same calendar date because that run was before 19:00 ET). This is expected-behaviour now, not a close of F1.

2. **Blocked actions at 0 should show the cap dialog.** Official Download at 0 on this family of tools showed the cap dialog on 2026-11-30. Sent F3 (unbadged preview PDF at 0 on some routes) is not re-opened as closed: the browser PowerPoint to PDF visit at 0 that evening showed only a 640×360 first-slide preview, with official Download not shown. A full unbadged preview-PDF at 0 was not repeated on #119’s own server route (gated). Leave F3 as in the sent report, with a rerun if a full preview PDF is still offered at 0.

Unchanged: F4 `.ppsx` / `.potx` / `.pptm` dead end (P1), Safari white first-slide preview on photo decks (F11), blog “Post Not Found”, no YouTube video, locales, charging already live-verified in the sent report (1 use per new result’s Download, Convert uncharged).

## 22 checks

| # | Check | Result | Evidence / severity |
|---|---|---|---|
| 1 | Capability | PARTIAL | Unchanged dead-end formats (F4, P1). F2 P0 still open on `.pptx → .ppt`. F1 metadata is only a partial fix. |
| 2 | Completeness vs competitors | PARTIAL | Unchanged (still no strip-properties option). That option would close the rest of F1. |
| 3 | Ease of use | PARTIAL | Unchanged (including Safari blank Before, F11). |
| 4 | Layout | PASS | Unchanged (iPhone SE 9 px overflow). | P2 |
| 5 | Payment process | PASS | Unchanged. Official Download at 0 shows the cap dialog. |
| 6 | Information correct | PARTIAL | Unchanged gaps, plus: the page still does not say what stays in a converted file (F1, not closed). PDF date should follow the visitor’s local timezone (5 December 2026 decision). |
| 7 | Indexing | PASS | Unchanged. |
| 8 | SEO | PARTIAL | Unchanged. |
| 9 | Blog post | FAIL | Unchanged: `/blog/presentation-converter` “Post Not Found”. |
| 10 | YouTube video | FAIL | Unchanged. |
| 11 | FAQ / guide correct | PARTIAL | Unchanged errors (F10). Add what stays inside a converted file, and that hidden groups can still appear in a `.ppt` made on the server. |
| 12 | Video shows current capability | N/A | No video. |
| 13 | Storage | PARTIAL | Unchanged (sign-in / pass dialogs; SIGNIN-NEEDED). |
| 14 | Sharing | PASS | Unchanged. |
| 15 | Downloads | PARTIAL | Real Downloads in the sent run were correct and badged. Official #119 server PDF was not re-downloaded on 2026-11-30 (rerun). Preview-at-0 (F3) not newly closed. |
| 16 | Usage count | PASS (live, sent) | Unchanged from the sent live result: 1 use per new result’s Download, Convert uncharged. This correction did not spend a use. |
| 17 | Category placement | PASS | Unchanged. |
| 18 | Site section | PASS | Unchanged. |
| 19 | AI need / demand | PASS | Unchanged. |
| 20 | Merge better? | PARTIAL | Unchanged (hub vs PowerPoint to PDF; Universal File Converter / File Conversion Studio). |
| 21 | Remove? | N/A | Keep. |
| 22 | Duplicates | PARTIAL | Unchanged. |

## Evidence

| File | SHA-256 / metadata |
|---|---|
| Browser official PDF `live-browser-download-P01-privacy.pdf` (129,460 B) | `809beda023478284f9f67c9e2b6d0d7a0969446fce0c6c8d03acb10db4e1c1e7` — Title `SECRET-DOCTITLE`; Author/Subject/Keywords absent; Creator/Producer FreeDailyPro; CreationDate `2026:12:01 00:18:49Z` (19:18 ET on 30 Nov) |
| Browser preview PDF `live-browser-preview-P01-privacy.pdf` | `8ed60448ff5f1a2e1031ae79a626df4986443ec783d6471f1e10e307364f8951` — same metadata, no trial mark |
| Saved #119 official PDF `saved-out-P01-pptx-pdf-P01-privacy.pdf` | `a3676710ec721d1169cf78d71c775c0f3a5564fd87a92dfbf62b926bf05fdb46` — full SECRET Title/Author/Subject/Keywords; LibreOffice 25.2.3.2 |
| Saved #119 server PDF `saved-srv-P01-pptx-pdf-01-pdf.pdf` | `8302f0c90f875f183547f5ffdb5e9c2c0ea774fb2852916ba7b9f6ce3d41a6b5` — same SECRET properties |
| Official `.pptx → .ppt` `item1-conv-pptx-to-ppt-P01-privacy.ppt` (553,472 B) | `1752e12ea725226bfd53ad093d30a9d1f550bd0c81653b0f0dfc902e0444b919` — F2 still visible as `SECRET-HIDDEN-GROUP text` on slide 4 in the local LO render |
| Slide-4 render `lo-render-pptx-to-ppt-slide4-hidden-group-visible.png` | `8c2078f8c95c368daa1b425ac5d2e16f6b2487142b7ac64768a10dd6eaca2bb6` |

## Still open / rerun

- Official #119 server PDF after convert, on a guest with uses, to see whether the morning SECRET/LibreOffice metadata is still present (F1, partial until then).
- Official `.ppt` / `.odp` input → PDF or PPTX for hidden group on slide 4 (first-slide preview only on 2026-11-30).
- PDF CreationDate in the visitor’s local timezone (5 December 2026 decision).
- F2 on `.pptx → .ppt` (P0 stands).
- F3 unbadged preview at 0, if a full PDF is still offered.
