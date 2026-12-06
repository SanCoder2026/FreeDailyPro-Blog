Sent: 2026-12-06 11:45 ET

# PRIORITIES — #255 Video Speed Changer

## P1 — ship first
1. Item (c): call `logUsageNow()` at the start of `VideoEditTool.run()` and return if the use is not allowed. Keep the DownloadButton cap, which already works. This is the shared VideoEditTool gap (same shell as #248, #250, #252, #253).
2. Print guard (a): hide Download / Drive / cloud / New / Share in print media at 0. Leave the $1 wording (already correct; keep it tier-aware for (b)).

## P2 — next
3. Add a blog post for this tool (none exists).
4. Translate H1 / blurb / drop copy; fix ja canonical in the document source; add or drop `/ar`.
5. Tighten 320/360 overflow.

## P3 — tidy
6. Cap-dialog mark sentence and “unlimited use”; strip wording; leftover toasts; optional JSON-LD day-pass offer; YouTube description should mention $1 / $4.99.

## Already good
Pitch is kept at every tested speed, including 3× and 4× `atempo` chains. Durations and frame counts follow source/speed; output fps stays at the source rate (capped at 60), not a doubled or halved rate. Slow-mo is a frame hold (9 unique hashes stay 9; colour runs scale 4×), matching the FAQ. Presets, 0.05-step slider and a custom 1.75× work. The range clamps out-of-range values. Silent, WebM and MOV 2× work. Fake and not-a-video messages work. Reset clears the file. Firefox 2× is byte-identical to Chromium. Download at 0 is gated. axe clean. The walkthrough UI matches the live tool and already shows $1 / $4.99 on screen.
