Sent: 2026-12-06 11:00 ET

# PRIORITIES — #250 Mute Video

## P1 — ship first
1. Item (c): call `logUsageNow()` at the start of `VideoEditTool.run()` (shared with #248 and later rotate / reverse / speed tools) and return if the use is not allowed. Honour `holdWhenTrialUsed` on the video branch of `ResultPreview`. Keep the DownloadButton cap, which already works.
2. Print guard (a): hide Download / Drive / cloud / New / Share in print media at 0. Leave the $1 wording (already correct; keep it tier-aware for (b)).

## P2 — next
3. Translate the H1, blurb, and drop copy; fix ja/zh/ko/id canonicals; decide on `/ar`.
4. Refresh the YouTube description and on-screen strip wording (keep $1 / $4.99; drop “ad-free unlimited”).
5. Tighten 320/360 overflow and slightly enlarge the primary actions on narrow viewports.

## P3 — tidy
6. Cap-dialog mark sentence and “unlimited use”; strip wording; “Upgrade to Pro”; optional JSON-LD day-pass offer.

## Already good
Lossless `-c:v copy -an` (video MD5 matches the source; audio stream is absent, not silent); no-audio / fake / non-video messages; Reset; Download gate at 0; Firefox byte parity; FAQ and blog accuracy (Professional, 10/day, $1, $4.99, 50/200 MB); axe clean; typo N/A; partial mute N/A.
