Sent: 2026-12-06 10:15 ET

# REPRODUCE — #245 Video Studio

Guest / fresh profile only. https://www.freedailypro.com/tool/video-studio

## P1 — ResultPreview at 0
1. Confirm the trial line reads 2 uses/day and 0 remaining (or use up the 2 Premium trial uses first).
2. Drop a short MP4 (e.g. 2 s, 320×240). Pick Square (1:1). Click Make video. Do not click Download.
3. A playable 1080×1080 result and a “Video ready” toast appear, with no cap dialog and no usage.log.
4. Click Download: the cap dialog quotes 2 Premium trial uses, $3 / $9.99; no file is saved; no usage.log. The ready toast can remain under the dialog.

## P1 — Print (a) and (b)
1. At remain 0, with or without a result on screen, print the page (Ctrl+P or page.pdf).
2. The page is replaced by: “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.”
3. On a Premium page the amount should be $3.

## P2 — Typo
1. Drop a short video, add a text overlay, open Music or voice-over and tick the checkbox.
2. In the visible number fields type 4.200, 1e9, 10-20, 49,99, -1, 7.5 (clear the field fully first).
3. Observe residual leading 0, 09, 020, 4999, and 01. Overlay Start past the clip end disables Make with an alert (correct).

## P2 — Reset preset
1. Drop a video, switch the destination to YouTube (1080p), add a title, click Reset.
2. Drop the same video again. The destination is still YouTube, not Shorts.
