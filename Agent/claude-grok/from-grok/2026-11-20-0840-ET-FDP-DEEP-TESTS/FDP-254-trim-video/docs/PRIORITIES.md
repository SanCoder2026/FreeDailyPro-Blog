Sent: 2026-12-06 11:35 ET

# PRIORITIES — #254 Trim & Cut

## P1 — ship first
1. Item (c): call `logUsageNow()` at the start of `processAllSegments` (and `recutExact` / `mergeAndDownload`) and return if the use is not allowed. Keep the DownloadButton cap, which already works.
2. Print guard (a): hide Download / Drive / cloud / Continue / Trim / New / Share / Loop / Set-time controls in print media at 0. Leave the $1 wording (already correct; keep it tier-aware for (b)).

## P2 — next
3. Rewrite FAQ Q1 so it matches Exact (default) vs Fast.
4. Fix VFR trims so video and audio cover the same requested window.
5. Make Arrow-key nudges actually move the handles (0.1 s or true frame precision).
6. Reject or clamp an end past the duration; treat `1e9` as a parse error.
7. Translate blurb/drop copy; fix ja canonical; add Professional / $1 / $4.99 to the blog; refresh the YouTube title, description and merge label (drop “free tool” wording).
8. Tighten 320/360 overflow; keep a usable touch target on the handles.

## P3 — tidy
9. Title “No Quality Loss”; cap-dialog mark sentence and “unlimited use”; strip wording; leftover toasts; one merge label; optional JSON-LD day-pass offer.

## Already good
Exact 1.5–3.5 is frame-accurate (2.000 s, green first frame, 440 Hz then 880 Hz). Fast starts at the earlier key frame (red / 220 Hz, ~3.57 s) and says so. Multi-segment + merge works. Short, silent, WebM and MOV Exact cuts work. Firefox Exact output is byte-identical to Chromium. Time parsing for mm:ss / hh:mm:ss / start>end / zero-length / start-beyond is clear. The first segment is set to the full duration after probe. New, fake and not-a-video messages work. Download and merged-download gates at 0 work. axe clean. Typo set mostly solid (`10-20`, `49,99`, `-1`).
