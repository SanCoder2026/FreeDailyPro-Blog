Sent: 2026-12-05 23:53 ET

Sent: 2026-12-05 23:51 ET

# FDP-118 PowerPoint to Video — correction v2

This **v2** supersedes the sent report in `FDP-118-powerpoint-to-video-2026-11-30.zip`. **The sent zip is unchanged.**

## What changed

1. **F1 P0 (hidden objects play in the video) — no longer reproduces; do not reopen unless a new live fail appears.** On 2026-11-30 after 19:12 ET, `P01-privacy.pptx` at defaults produced an in-page MP4 (139,053 B, 15 s, 1280×720, 3 slides × 5 s). Official Download was gated (that profile jumped to 10/10). The player file did **not** show the hidden shape, hidden group, hidden picture, or the off-slide parked shape. The current `pptxRasterize-N8xMuyGR.js` (read-only, 2026-12-05; SHA-256 `2c3975bec07e21785595b1b8e97b2497d3a4d962e515316c4d71195959bbb8eb`) still strips `p:cNvPr hidden="1"` / `"true"` before drawing. This tool shares `PowerPointToMedia` with #115.

2. **Charging (sent F3 “one use per page load”) — superseded by the shared live pattern.** Convert/Make is uncharged. Official Download of a new result usually cost **1 use** (10→9) on sibling C12 tools that evening. This tool’s official Download was gated on the retest profile, so the 1-use figure for an official MP4 is from the shared button, not a saved `S03-layout.mp4`. Same-result re-download was unmetered on #117. A 6-slide ZIP on #117 jumped 0→10; do not generalise that to one MP4 without a rerun.

3. **Save at 0 (sent F2, P1) — still true.** At 0 remaining, official Download showed the cap dialog, but the `<video>` was 1280×720, 15 s, `controlsList` null (no `nodownload`). A fetch of `video.src` returned the same 139,053 B `video/mp4`. `contextmenu` was not cancelled. That remains a P1, and it sits against the 5 December 2026 owner decision that a blocked action at 0 should show the cap dialog (the unofficial player/`src` path does not).

4. **PDF date decision** does not change this tool’s official output (it writes an MP4).

Unchanged: completeness vs PowerPoint Export (no narration, transitions, animations, embedded video, 4K, WebM, vertical preset), size-estimate error, SmartArt tip, engine-size wording, blog “Post Not Found”, no YouTube video, 9 px iPhone overflow, GIF↔Video switch question.

## 22 checks

| # | Check | Result | Sev |
|---|---|---|---|
| 1 | Capability | PASS | MP4 made for valid decks in the sent run; 2026-11-30 P01 in-page MP4 has no hidden objects. |
| 2 | Completeness vs competitors | PARTIAL | Unchanged. | P2 |
| 3 | Ease of use | PASS | Unchanged. | — |
| 4 | Layout | PASS | Unchanged (iPhone SE 9 px overflow; 32 px targets). | P2 |
| 5 | Payment | PASS | Unchanged. Official Download at 0 shows the cap dialog. | — |
| 6 | Information correct | PARTIAL | Unchanged copy issues. The hidden-objects silence can be updated: those objects are left out of the pictures that make the video. | P2 |
| 7 | Indexing | PASS | Unchanged. | — |
| 8 | SEO | PASS | Unchanged (hreflang en/es only remains a small gap). | P2 |
| 9 | Blog post | FAIL | Unchanged: “Post Not Found”. | P2 |
| 10 | YouTube video | FAIL | Unchanged. | P2 |
| 11 | FAQ / usage guide | PASS | Unchanged (narration/limits honest). Mention hidden objects are left out. | — |
| 12 | Video shows current capabilities | N/A | No product video. | — |
| 13 | Storage | N/A | Cloud storage needs sign-in (SIGNIN-NEEDED). | — |
| 14 | Sharing | PASS | Unchanged. | — |
| 15 | Downloads | FAIL (P1) | Official Download is blocked at 0 (expected, cap dialog). The player still hands over the full MP4 (F2, confirmed 2026-11-30). | P1 |
| 16 | Usage count | PARTIAL | **Changed.** Not one use per page load. Make uncharged; official new Download usually 1 use on the shared button; same-result re-download unmetered on #117. Official MP4 Download charging is a rerun (gated that evening). | P2 |
| 17 | Categorization | PASS | Unchanged. | — |
| 18 | Correct section | PASS | Unchanged. | — |
| 19 | AI need/demand | PASS | Unchanged (slides to MP4 for YouTube/LinkedIn/screens). | — |
| 20 | Merge better? | PARTIAL | Keep the page; GIF↔Video switch remains a question (F11). | Q |
| 21 | Remove? | N/A | Keep. | — |
| 22 | Duplicates | PARTIAL | Same component as PowerPoint to GIF (F11). | Q |

## Evidence

| File | SHA-256 / note |
|---|---|
| In-page / player MP4 `item1-video-P01-el.mp4` (139,053 B, 15 s, 1280×720) | `d4842eaa2e634aba906f92b56fbe3bdd07de510ee855280187211f5f6fd9e12b` |
| `pptxRasterize-N8xMuyGR.js` (2026-12-05, read-only) | `2c3975bec07e21785595b1b8e97b2497d3a4d962e515316c4d71195959bbb8eb` |

## Still open / rerun

- Official Download of a new MP4 with uses remaining (file name `S03-layout.mp4`, 1 use vs 0→10 jump, bytes equal the player blob, trial badge if any — sent report expected none).
- After any F2 fix: no full unbadged MP4 via the player `src` / right-click at 0; official Download at 0 should keep showing the cap dialog.
