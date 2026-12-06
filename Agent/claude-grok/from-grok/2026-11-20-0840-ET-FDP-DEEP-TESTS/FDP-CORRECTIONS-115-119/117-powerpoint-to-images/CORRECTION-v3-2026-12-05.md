Sent: 2026-12-05 23:53 ET

Sent: 2026-12-05 23:51 ET

# FDP-117 PowerPoint to Images — correction v3

This **v3** supersedes the sent report in `FDP-117-powerpoint-to-images-2026-11-30.zip` and the sent **v2** correction in `FDP-117-powerpoint-to-images-2026-11-30-v2.zip` (2026-11-30 08:43 ET). **Neither sent zip is edited.**

v2 corrected one line: the hidden group on slide 4 of `P01-privacy.pptx` is a normal visible slide (slide 3 is the hidden slide) and was drawn **with the default settings**. That was true of the morning build. It is **not** true of the 2026-11-30 19:12 ET retest. The P0 should not be reopened unless a new live fail appears.

The sent report’s 22-row table used custom labels. This correction uses the standing 22 checks, mapped from that table and the sent findings.

## What changed

1. **F1 P0 (hidden objects drawn) — no longer reproduces.** Chromium and WebKit in-page grids of `P01-privacy.pptx` (PNG, Standard 1280, hidden slides off) did not show the hidden shape, hidden group, hidden picture (0 pink pixels), or the off-slide parked shape. Official Download was gated on the Chromium profile that evening (already 10/10); the verdict stands on the delivered-equivalent in-page pictures (`images-grid/01.png`, `02.png`, `03.png`). A read-only load on 2026-12-05 confirmed `pptxRasterize-N8xMuyGR.js` still removes `p:cNvPr hidden="1"` / `"true"` shapes before drawing (SHA-256 `2c3975bec07e21785595b1b8e97b2497d3a4d962e515316c4d71195959bbb8eb`). Off-slide, crops, covered pictures, notes, comments and EXIF/GPS were already clean in the sent report.

2. **Charging (sent F3 “one use per page load”) — superseded by live numbers on this exact tool.** Fresh Chromium profile, `S03-layout.pptx`, PNG Standard, one page load (2026-11-30 item 7):
   - Convert to pictures: **0 uses** (strip stayed 10 remaining, `usageToday` 0).
   - First official Download: **jumped to 0 remaining / `usageToday` 10** and saved `S03-layout-slides-png.zip` (515,580 B) with **no cap dialog**.
   - Second Download of the **same** ZIP at 0 remaining: **file saved again, no dialog**, counter unchanged.
   - On other C12 tools that evening, a first official Download of a **single** result took **1 use** (10→9), not 10. The 0→10 jump on this 6-slide ZIP is real on that profile and should not be generalised without a 1-slide repeat (not finished; the IP then stayed at 10/10).

3. **Save at 0 (sent F2, P1) — still true.** At 0 remaining, official Download showed the cap dialog, but the grid still showed three full-size 1920×1080 JPEG blobs; a fetch of `img.src` returned 37–63 KB JPEGs; `contextmenu` was not cancelled. That remains a P1 against the rule that a real way to take the file at 0 is a gate gap, and against the 5 December 2026 owner decision that a blocked action at 0 should show the cap dialog (the unofficial path does not).

4. **PDF date decision** does not change this tool’s official output (JPG/PNG or a ZIP of them).

Unchanged: WebKit/iPhone blank early photo slides (sent F5, P1) was **not** re-run on G07 in this correction (the hidden-object WebKit grid on P01 matched Chromium). Remote linked-picture fetch (F4), badge-on-trial-download (code), no blog/video, locales, overflow, and ad-slot placement are unchanged.

## 22 checks

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PASS | pptx → JPG/PNG still works (~1 s for 6 slides). Hidden Selection-Pane objects are no longer drawn (F1 P0 closed). |
| 2 | Completeness | PARTIAL | Unchanged: no WebP, no slide range, no DPI, no transparency, fixed JPEG quality ≈79. |
| 3 | Ease of use | PASS | Unchanged. |
| 4 | Layout | PARTIAL | Unchanged: iPhone SE 9 px overflow; 32 px tap targets. |
| 5 | Payment | PASS | Unchanged: Day Pass → email; Monthly → Stripe (stopped). Official Download at 0 shows the cap dialog. |
| 6 | Information correct | PARTIAL | Unchanged tip/password “damaged” wording (F6). The page can now say hidden Selection-Pane objects are left out. |
| 7 | Indexing | PASS | Unchanged (200, canonical). |
| 8 | SEO | PARTIAL | Unchanged: hreflang en/es only. |
| 9 | Blog post | FAIL | Unchanged: no blog post. |
| 10 | YouTube video | FAIL | Unchanged: no video. |
| 11 | FAQ / guide | PARTIAL | Unchanged conflicts (F6); add that hidden objects are left out. |
| 12 | Video accuracy | N/A | No video. |
| 13 | Storage | N/A (sign-in) | Unchanged. SIGNIN-NEEDED for Drive / cloud storage. |
| 14 | Sharing | PASS | Unchanged: Share copies the tool link. |
| 15 | Downloads | FAIL (P1) | Official Download is capped at 0, but full-size unmarked grid pictures can still be saved (F2, confirmed 2026-11-30). Same-ZIP re-download at 0 also saved with no dialog. |
| 16 | Usage count | PARTIAL | **Changed.** Not one use per page load. Convert is uncharged. A single-result official Download usually cost 1 use on sibling tools; this 6-slide ZIP jumped 0→10. Same-result re-download unmetered, including at 0. 1-slide repeat is a rerun. |
| 17 | Categorization | PASS | PowerPoint & Slides. |
| 18 | Correct section | PASS | Unchanged. |
| 19 | AI need / demand | PASS | Unchanged demand for “pptx to jpg/png”. |
| 20 | Merge? | PARTIAL | Same renderer as HTML Exact look, GIF, Video, and the browser PowerPoint to PDF raster path. |
| 21 | Remove? | N/A | Keep. |
| 22 | Duplicates | PARTIAL | Overlap with Exact look HTML and the raster PDF path; outputs differ. |

## Evidence

| File | SHA-256 |
|---|---|
| `images-grid/01.png` | `0e4a7d719f6d4a44aa7192107fdb9837c8785478819288824ec756027b31874a` |
| `images-grid/02.png` | `007928f31ace687714aea2973883ead428a294c1fa5ab9f01551cdebb3117f80` |
| `images-grid/03.png` | `9382c1d55b8335e658f90e77ff5cb661d6f233cd58c0d96e12901934c6d9ef58` |
| `item7-A-S03-layout-slides-png.zip` (515,580 B) | `3cf41e298dc086a22123655d35e17bcb665975ac73f563cec2ff5dfbaa16cf6f` |
| `pptxRasterize-N8xMuyGR.js` (2026-12-05, read-only) | `2c3975bec07e21785595b1b8e97b2497d3a4d962e515316c4d71195959bbb8eb` |

## Still open / rerun

- 1-slide official Download charging (does it take 1 use, or can it jump 0→10 like the 6-slide ZIP?).
- After any F2 fix: no full-size unmarked picture via right-click / long-press at 0; official Download at 0 should keep showing the cap dialog.
- WebKit/iPhone G07 photo slides (sent F5) not re-run in this correction.
