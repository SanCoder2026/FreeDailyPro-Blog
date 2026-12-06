Sent: 2026-12-06 11:10 ET

# PRIORITIES — #251 Reframe & Resize Video

## P1 — ship first
1. Item (c): call `logUsageNow()` at the start of `useMediaJob.run()` (shared with #245 Video Studio) and return if the use is not allowed. Honour `holdWhenTrialUsed` on the video branch of `ResultPreview`. Keep the DownloadButton cap, which already works.
2. Print guard (a): hide Download / Drive / cloud / New / Share in print media at 0. Leave the $1 wording (already correct; keep it tier-aware for (b)).

## P2 — next
3. Translate the H1, blurb, and drop copy; fix ja/zh/ko/id canonicals; decide on `/ar`.
4. Add a YouTube walkthrough and a dedicated blog that match Professional 10/day, $1, $4.99 and the current presets / fit modes.
5. Clearer typo / rounding messages on custom width and height (`10-20`, `49,99`, silent 63→64).
6. Tighten 320/360 overflow and slightly enlarge the primary actions on narrow viewports.

## P3 — tidy
7. Title suffix; cap-dialog mark sentence and “unlimited use”; strip wording; optional JSON-LD day-pass offer; stale toasts.

## Already good
Lossless-enough re-encode at CRF 21 with correct SAR/DAR and preserved audio; even rounding of odd custom sizes and odd inputs; three fit modes including a draggable crop window; Reset; Download gate at 0; Firefox byte parity; FAQ accuracy; axe clean.
