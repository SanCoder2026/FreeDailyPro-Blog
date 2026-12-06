Sent: 2026-12-06 11:26 ET

# PRIORITIES — #253 Rotate Video

## P1 — ship first
1. Item (c): call `logUsageNow()` at the start of `VideoEditTool.run()` (shared with #248 / #250 / #252 and later speed / trim tools) and return if the use is not allowed. Honour `holdWhenTrialUsed` on the video branch of `ResultPreview`. Keep the DownloadButton cap, which already works.
2. Print guard (a): hide Download / Drive / cloud / Compress / New / Share in print media at 0. Leave the $1 wording (already correct; keep it tier-aware for (b)).

## P2 — next
3. Rewrite the quality FAQ so it describes the lossless flag path and when a re-encode actually happens.
4. Make forced re-encode of odd / yuv444p clips succeed (even sides, yuv420p) with an honest message, not the generic phone-codec toast.
5. Translate the H1, blurb, and drop copy; fix ja/zh/ko/id canonicals; put the full hreflang set in the document source.
6. Refresh the YouTube About, controls, and strip wording (keep $1 / $4.99; drop the banned phrasing; show the flag path and the re-encode checkbox).
7. Tighten 320/360 overflow; fix the two axe hits.

## P3 — tidy
8. Title suffix; cap-dialog mark sentence and “unlimited use”; strip wording; leftover toasts; optional JSON-LD day-pass offer.

## Already good
Lossless 90/180 on MP4/MOV (picture and sound MD5-identical to the source; Display Matrix angles are correct; player corners match 90 CW / 90 CCW / 180). Forced re-encode bakes pixels correctly. Mirror and flip corners are correct. An already-flagged clip is re-encoded and compounded (180°). WebM re-encodes to MP4; MOV is lossless; silent stays silent; duration and fps are preserved. Firefox byte parity on both the flag path and flipH. Reset, fake, and not-a-video messages work. Download gate at 0 works. Blog accuracy (Professional, 10/day, $1, $4.99, 50/200 MB, fast/slow split). Typo N/A.
