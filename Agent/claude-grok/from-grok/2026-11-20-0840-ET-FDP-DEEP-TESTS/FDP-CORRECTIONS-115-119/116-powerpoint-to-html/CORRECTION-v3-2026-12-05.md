Sent: 2026-12-05 23:53 ET

Sent: 2026-12-05 23:51 ET

# FDP-116 PowerPoint to HTML — correction v3

This **v3** supersedes the sent report in `FDP-116-powerpoint-to-html-2026-11-30.zip` and the sent **v2** correction in `FDP-116-powerpoint-to-html-2026-11-30-v2.zip` (2026-11-30 08:07 ET). **Neither sent zip is edited.**

v2 had said Exact look also **draws** Selection-Pane hidden shapes, hidden pictures and hidden groups (shared `pptxRasterize`). That was true of the morning build. It is **not** true of the 2026-11-30 19:12 ET retest, and the current shipped module still strips those objects (read-only check, 2026-12-05).

## What changed

1. **Original hidden-object P0 — no longer reproduces on hidden shape, hidden group, or hidden picture.** With `P01-privacy.pptx` at defaults (hidden slides off):
   - Text and pictures HTML: hidden shape/group/picture text is **absent**. **FAIL remains** for off-slide text: `<p>SECRET-OFFSLIDE text placed outside the slide</p>` is published as a normal paragraph in slide 1 (`item1-html-text-P01-P01-privacy.html`, 60,321 B, 1 use).
   - Exact look HTML: bitmaps 1600×900 do **not** draw the hidden shape, group, or picture, and do not draw the off-slide parked shape. **FAIL remains** for off-slide text in `alt` and `<div class="sr">` (`item1-html-exact-P01-P01-privacy.html`, 132,229 B, 1 use).
   - This residual is an **off-slide content leak (P1)**, not the original hidden-shape P0. Do not reopen the P0 unless a new live fail appears.

2. **Current code (read-only, 2026-12-05, no Download).** `PowerPointToHtml-Cm0MuvWM.js` (SHA-256 `8c72b461b3754eeebd25ba76fdadde5ec98562e3df59e19f760155246c547f0f`) runs the rasterizer’s hidden-XML strip (`pptxRasterize` export `b`) on the slide XML before text is extracted. Off-slide shapes have no `hidden="1"`, so they still flow into paragraphs / `alt` / `.sr`. That matches the 2026-11-30 files.

3. **Charging — superseded by live numbers, not the sent “one use per page load” claim.** Official Download of a new HTML cost **1 use** (10→9) for both modes; preview build cost **0**. Same-result re-download was unmetered on the shared button that evening (#117). A clean 0-use “Save Frame As” retest was not completed (that profile started at 10 remaining). Official Download at 0 should show the cap dialog (5 December 2026 owner decision).

4. **PDF date decision** does not change this tool’s official output (it writes HTML).

Unchanged: picture overflow / 0.5cqw text, phone scaling, sticky opt-ins (F5), remote pictures, blog “Post Not Found”, no YouTube video, password deck “damaged”, hyperlinks dropped, locales.

## 22 checks

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PASS | Fast in both modes. Hidden Selection-Pane objects are no longer published. Off-slide text still is (P1 residual). |
| 2 | Completeness | PARTIAL | Unchanged (no hyperlinks, no RTL direction, no picture-size option; charts/SmartArt listed as omitted). |
| 3 | Ease of use | PASS | Unchanged; sticky opt-ins remain a trap (F5). |
| 4 | Layout | PARTIAL | Unchanged (overflow / clipped pictures; phone slide scaled, not reflowed). |
| 5 | Payment | PASS | Unchanged. At 0, official Download shows the cap dialog. |
| 6 | Information correct | PARTIAL | Unchanged overstatements. Privacy text still says nothing about off-slide text or metadata. Hidden-object silence can be updated: those objects are left out; parked off-slide text is not. |
| 7 | Indexing | PASS | Unchanged. |
| 8 | SEO | PARTIAL | Unchanged (hreflang en/es; /de /hi /ja 200 with English title; /ar 404). |
| 9 | Blog | FAIL | Unchanged: `/blog/powerpoint-to-html` “Post Not Found”. |
| 10 | YouTube | FAIL | Unchanged. |
| 11 | FAQ / guide | PARTIAL | Add that hidden Selection-Pane objects are left out, and that text parked off the slide can still appear in Text mode and in Exact look `alt` / screen-reader text. |
| 12 | Video accuracy | N/A | No video. |
| 13 | Storage | PARTIAL (sign-in) | Unchanged. |
| 14 | Sharing | PASS | Unchanged. |
| 15 | Downloads | PARTIAL | Official new-file Downloads succeeded at 1 use each on 2026-11-30. Save-at-0 via the preview iframe / “Save Frame As” is still a **rerun**. |
| 16 | Usage count | PARTIAL | **Changed.** Not one use per page load. 1 official Download = 1 use; preview uncharged. Same-result re-download unmetered on the shared button (#117). |
| 17 | Category placement | PASS | Unchanged. |
| 18 | Section | PASS | Unchanged. |
| 19 | AI need / demand | MEDIUM | Unchanged. |
| 20 | Merge? | NO (question) | Unchanged (Exact look still overlaps PowerPoint to Images). |
| 21 | Remove? | NO | |
| 22 | Duplicates | NONE | Sibling tools have different outputs. Related links still miss Video and GIF. |

## Evidence

| File | SHA-256 |
|---|---|
| `item1-html-text-P01-P01-privacy.html` (60,321 B) | `775b2888406dec600da5c23bdd65f53945869ecb24b0e4691b0a745abd225741` |
| `item1-html-exact-P01-P01-privacy.html` (132,229 B) | `9dcb5ea8ba6b84a8ad2444ca11ebb763cd101f9012bb0ed497a7761cc9c092d2` |
| `pptxRasterize-N8xMuyGR.js` (2026-12-05, read-only) | `2c3975bec07e21785595b1b8e97b2497d3a4d962e515316c4d71195959bbb8eb` |
| `PowerPointToHtml-Cm0MuvWM.js` (2026-12-05, read-only) | `8c72b461b3754eeebd25ba76fdadde5ec98562e3df59e19f760155246c547f0f` |

## Still open / rerun

- Off-slide text leak in Text mode `<p>` and Exact look `alt` / `.sr` (P1 residual).
- Clean 0-use save of the full HTML (Firefox “This Frame → Save Frame As” or blob `src`) while official Download stays behind the cap dialog.
