Sent: 2026-12-05 23:53 ET

Sent: 2026-12-05 23:51 ET

# FDP-115 PowerPoint to GIF — correction v2

This **v2** supersedes the sent report in `FDP-115-powerpoint-to-gif-2026-11-30.zip` (tested 2026-11-30 06:20–06:48 ET). **The sent zip is unchanged.** This file is the correction.

## What changed

1. **Hidden-object P0 (shared renderer) — no longer reproduces; do not reopen unless a new live fail appears.** A guest retest on 2026-11-30 after 19:12 ET (UTC day `2026-12-1`, after that afternoon’s deploy) dropped `P01-privacy.pptx` at default settings (hidden slides off). The official GIF `item1-gif-P01-P01-privacy.gif` (33,939 B, 3 unique frames, 1 trial use) did **not** draw the Selection-Pane hidden shape, hidden group, hidden picture, or the off-slide parked shape. On 2026-12-05 a read-only load of the live page (no Make, no Download) showed the current `pptxRasterize-N8xMuyGR.js` still strips any `p:cNvPr hidden="1"` or `"true"` parent (`sp`, `pic`, `grpSp`, `graphicFrame`, `cxnSp`) from the slide XML before drawing. SHA-256 of that module: `2c3975bec07e21785595b1b8e97b2497d3a4d962e515316c4d71195959bbb8eb`.

2. **“One use per page load” (sent F2 / check 16) — superseded by live numbers.** Charge is at official Download, not at Make the GIF. When the counter worked on 2026-11-30, one official GIF Download cost **1 use** (10→9 remaining). Make/Convert itself cost **0**. Same-result re-download was unmetered on the shared Download button that evening (verified on #117; not repeated on this GIF). A 6-slide ZIP on #117 jumped 0→10; that jump should not be generalised to a 1-frame GIF without a rerun.

3. **Save-at-0 (sent F1, P1) — not closed.** The 2026-11-30 0-use row for this tool was contaminated (that profile started at 10 remaining and official Download succeeded). The in-page preview that evening was a 640×360 GIF whose `src` was fetchable. A clean “right-click / long-press saves the full GIF at 0 uses” retest is still a **rerun** (metered or 0-use save). Official Download at 0, when the cap applied on sibling tools that evening, showed the cap dialog. Under the 5 December 2026 owner decision, a blocked action at 0 should show that dialog; unofficial save paths are still a gap if they hand over the file.

4. **PDF date decision** does not change this tool’s official output (it writes a GIF, not a PDF).

Unchanged from the sent report unless listed above: completeness vs PowerPoint 365 export, blog “Post Not Found”, no YouTube video, locale/hreflang limits, SmartArt tip, size-estimate error, cap-dialog mark wording on a format that carries no mark, and the merge question with PowerPoint to Video.

## 22 checks

| # | Check | Result | Evidence | Severity |
|---|---|---|---|---|
| 1 | Capability | PASS | 41 GIFs in the sent run; 2026-11-30 official P01 GIF 3 frames, hidden objects not drawn. | — |
| 2 | Completeness vs competitors | PARTIAL | Unchanged: no animations, transitions, embedded media, slide range, transparent background, or quality levels vs PowerPoint 365 export. | P2 |
| 3 | Ease of use | PASS | Unchanged. | — |
| 4 | Layout | PASS | Unchanged (24 px Loop checkbox on iPhone). | P3 |
| 5 | Payment | PASS | Unchanged: Day Pass email prompt; Monthly Stripe (stopped). Cap dialog offers both. | — |
| 6 | Information correct | PARTIAL | Unchanged copy issues (SmartArt tip, “flat diagrams”, engine size, size estimate, cap-dialog mark sentence on a format with no mark). Hidden-object silence is less severe now that the renderer skips hidden shapes; still worth a line in the FAQ. | P2 |
| 7 | Indexing | PASS | Unchanged. | — |
| 8 | SEO | PARTIAL | Unchanged (hreflang en/es/x-default; locale titles in English). | P3 |
| 9 | Blog post | FAIL | Unchanged: `/blog/powerpoint-to-gif` “Post Not Found”. | P2 |
| 10 | YouTube video | FAIL | Unchanged. | P2 |
| 11 | FAQ / guide | PARTIAL | Unchanged, plus the FAQ should say hidden Selection-Pane objects are left out. | P3 |
| 12 | Video accuracy | N/A | No video. | — |
| 13 | Storage | N/A (sign-in) | Unchanged. SIGNIN row. | — |
| 14 | Sharing | PASS | Unchanged. | — |
| 15 | Downloads | PARTIAL | Official Download is gated at 0 with the cap dialog (sibling confirmation 2026-11-30). A clean full-GIF save-at-0 retest is still a rerun (sent F1). | P1 (open) |
| 16 | Usage count | PARTIAL | **Changed.** Not “one use per page load.” Official Download of a new GIF cost 1 use (10→9); Make cost 0. Same-result re-download unmetered on the shared button (#117 that evening). 6-slide ZIP 0→10 jump is a sibling anomaly, not re-run here. | P2 (metering anomalies still open) |
| 17 | Categorization in section | PASS | Unchanged. | — |
| 18 | Correct section | PARTIAL | Unchanged (cross-link Video Tools / GIF tools). | P3 |
| 19 | AI need/demand | N/A (low) | Unchanged. | — |
| 20 | Not full-featured / merge? | PARTIAL | Unchanged (shared component with PowerPoint to Video). | P2 |
| 21 | Useless / no demand | N/A | Keep. | — |
| 22 | Duplicates | PARTIAL | Unchanged. | P3 |

## Evidence

| File | SHA-256 / note |
|---|---|
| Clarification retest GIF `item1-gif-P01-P01-privacy.gif` (33,939 B, 3 frames) | `945ffd893770b10aefc96a69fdfdf410dd6bf491f26287370269b68c34596886` |
| Source deck `P01-privacy.pptx` | Same canaries as #117 P01 (hidden shape/picture on slide 1, hidden group on slide 4, off-slide `SECRET-OFFSLIDE`, hidden slide 3). |
| Live module `pptxRasterize-N8xMuyGR.js` (read-only, 2026-12-05) | `2c3975bec07e21785595b1b8e97b2497d3a4d962e515316c4d71195959bbb8eb` |
| Full retest write-up | `/workspace/deep/clarifications/2026-11-30-1929-ET-CLARIFICATION-REPLY.md` items 1, 2, 7 |

## Still open / rerun

- Clean 0-use save of the full GIF (right-click, drag, iPhone long-press) after any preview change; official Download should stay behind the cap dialog.
- Same-result vs new-result charging on this page with a guest that has uses (Professional pool was treated as exhausted for UTC day `2026-12-6`; this correction did not spend a use).
