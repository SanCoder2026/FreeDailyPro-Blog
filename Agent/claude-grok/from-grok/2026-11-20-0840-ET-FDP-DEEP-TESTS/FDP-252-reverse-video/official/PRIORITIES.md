Sent: 2026-12-06 11:18 ET

# PRIORITIES — #252 Reverse Video

## P1 — ship first
1. Item (c): call `logUsageNow()` at the start of `VideoEditTool.run()` (shared with #248 / #250 and later rotate / speed / trim tools) and return if the use is not allowed. Honour `holdWhenTrialUsed` on the video branch of `ResultPreview`. Keep the DownloadButton cap, which already works.
2. Print guard (a): hide Download / Drive / cloud / New / Share in print media at 0. Leave the $1 wording (already correct; keep it tier-aware for (b)).

## P2 — next
3. Translate the H1, blurb, and drop copy; fix ja/zh/ko/id canonicals; decide on `/ar`; put the full hreflang set on the English page.
4. Refresh the YouTube description and on-screen strip wording (keep $1 / $4.99; drop the banned phrasing; reshoot the stale “9 remaining” moment).
5. Preserve VFR duration / frame count, or document the CFR conversion.
6. Tighten 320/360 overflow and slightly enlarge the primary actions on narrow viewports.

## P3 — tidy
7. `setsar=1` on the 480p path; optional pre-run max-length estimate; cap-dialog mark sentence and “unlimited use”; strip wording; leftover toasts; optional JSON-LD day-pass offer.

## Already good
Picture and sound reverse together and match the claim (frame-hash first/last swap is pixel-identical; audio PCM correlation vs reversed source is 1.0). Duration and fps are preserved on CFR sources. Silent clips stay silent. WebM / MOV become a playable MP4. Short 3-frame clips work. 480p shrinks 720p to 854×480. Reset, fake, and not-a-video messages work. Download gate at 0 works. Firefox byte parity. FAQ and blog accuracy (Professional, 10/day, $1, $4.99, 50/200 MB, 480p, piece budget, Merge for boomerang). axe clean. Typo N/A. Boomerang N/A (documented via Merge Videos).
