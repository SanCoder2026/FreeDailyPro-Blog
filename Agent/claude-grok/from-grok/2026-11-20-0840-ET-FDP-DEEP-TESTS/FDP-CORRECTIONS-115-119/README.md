Sent: 2026-12-05 23:53 ET

# FDP corrections — #115–#119 F1 — 5 December 2026 (America/New_York)

Sent: 2026-12-05 23:51 ET

Desk-first corrections owed after the 2026-11-30 19:29 ET clarification retest. **No sent tool zip was edited.** Both trial pools were treated as exhausted for UTC day `2026-12-6`; this pack did not spend a trial use. Read-only page loads (no Make/Convert/Download) were used only to confirm the current `pptxRasterize` hidden-object strip and `pdfMetadata` helper. Live file proof is the 2026-11-30 after-deploy guest retest (`clarifications/2026-11-30-1929-ET-CLARIFICATION-REPLY.md` items 1, 2, 6 and 7).

The 5 December 2026 owner decisions that touch these tools are applied as expected behaviour: a PDF should print the visitor’s local date, not UTC; a blocked action at 0 should show the cap dialog.

## What changed per tool

| Tool | New file | Supersedes | What changed | Priority change | Still open / rerun |
|---|---|---|---|---|---|
| #115 PowerPoint to GIF | `115-powerpoint-to-gif/CORRECTION-v2-2026-12-05.md` | `FDP-115-powerpoint-to-gif-2026-11-30.zip` | Hidden shape/group/picture and off-slide parked shape are no longer drawn in the official P01 GIF. Charging is at official Download (usually 1 use); Make is uncharged — not “one use per page load.” | Hidden-object P0 **closed** (do not reopen unless a new live fail). | Clean 0-use full-GIF save (sent F1) was not isolated on 2026-11-30. Official Download charging on this page with uses remaining. |
| #116 PowerPoint to HTML | `116-powerpoint-to-html/CORRECTION-v3-2026-12-05.md` | Sent report **and** `FDP-116-powerpoint-to-html-2026-11-30-v2.zip` (v2 had said Exact look still draws hidden objects) | Hidden shape/group/picture no longer in Text mode or Exact look bitmaps. Residual **P1**: off-slide text `SECRET-OFFSLIDE` is still a normal `<p>` in Text mode, and still in Exact look `alt` / `.sr`. Charging: 1 official Download = 1 use; preview uncharged. | Original hidden-object P0 **closed**. Residual off-slide leak is P1, not P0. | Off-slide leak. Clean 0-use “Save Frame As” / blob save. |
| #117 PowerPoint to Images | `117-powerpoint-to-images/CORRECTION-v3-2026-12-05.md` | Sent report **and** `FDP-117-powerpoint-to-images-2026-11-30-v2.zip` | Hidden objects no longer drawn in Chromium and WebKit P01 grids. Charging live on this tool: Convert uncharged; 6-slide PNG ZIP jumped 0→10 on first Download; same ZIP saved again at 0 with no cap dialog. Full-size grid pictures still saveable at 0 (F2). | Hidden-object P0 **closed**. Save-at-0 P1 **stands**. | 1-slide Download charging repeat. F2 after a fix. WebKit G07 photo slides (sent F5) not re-run here. |
| #118 PowerPoint to Video | `118-powerpoint-to-video/CORRECTION-v2-2026-12-05.md` | `FDP-118-powerpoint-to-video-2026-11-30.zip` | Hidden objects no longer play in the 15 s P01 in-page MP4. Official Download was gated that evening. Player `src` at 0 still returns the full MP4 (`controlsList` null). Charging pattern is the shared one (not “one use per page load”). | Hidden-object P0 **closed**. Save-at-0 P1 **stands**. | Official MP4 Download with uses remaining (name, 1 use vs 0→10, badge). F2 after a fix. |
| #119 Presentation Converter (F1) | `119-presentation-converter/CORRECTION-v2-2026-12-05.md` | `FDP-119-presentation-converter-2026-11-30.zip` | **F1 partial, not closed:** browser PowerPoint to PDF strips Author/Subject/Keywords; Title `SECRET-DOCTITLE` remains; Producer is FreeDailyPro, not LibreOffice. Saved #119 server PDFs still carry the full SECRET properties and LibreOffice 25.2.3.2. Official #119 PDF was not re-downloaded on 2026-11-30. **F2 P0 stands** on official `.pptx → .ppt` (`SECRET-HIDDEN-GROUP` on slide 4). Browser PDF CreationDate is UTC (`2026:12:01 00:18:49Z` = 19:18 ET on 30 Nov), which does not match the local-date decision. | F1 **partial**. F2 P0 **not closed**. | Official #119 server PDF with uses remaining. `.ppt`/`.odp` input routes for hidden group. Local PDF date. F3 preview at 0. |

Each correction includes the full 22-check PASS/FAIL/N-A table. #117’s sent table used custom labels; v3 maps those findings onto the standing 22 checks.

## Pool note (read-only loads only)

On 2026-12-05 23:48 ET, read-only visits flickered: some fresh Professional contexts opened at 10 remaining, others at 0 with `usageToday` already 10. No Convert or Download was clicked. Metered rows stay marked as reruns.

## Evidence in this zip

Copies of the 2026-11-30 clarification files named in the notes (P01 GIF, Video MP4, HTML both modes, Images grid, `.pptx → .ppt` and its slide-4 render, browser and saved server PDFs, #117 6-slide ZIP). Plus the five correction notes.
