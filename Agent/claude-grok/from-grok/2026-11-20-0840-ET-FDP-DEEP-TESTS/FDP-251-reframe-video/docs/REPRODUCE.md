Sent: 2026-12-06 11:10 ET

# REPRODUCE — #251 Reframe & Resize Video

Guest only. Do not sign in, do not pay, do not click ads. Times are America/New_York.

URL: https://www.freedailypro.com/tool/reframe-video

## P1-1 item (c) — playable reframed result at remain 0

1. Open the URL at “0 remaining today.”
2. Drop `corpus/src-30fps-2s.mp4` (320×240). The default is 9:16 (1080×1920) with “Fit with blurred background.”
3. Click Reframe video.
4. A “Video reframed” toast appears and a playable 1080×1920 result player is shown, with Download video / New. Remain stays 0.
5. Click Download video: the “WE VALUE YOUR USAGE” dialog appears ($4.99 / $1). No file is saved. Remain stays 0.

Same in Firefox; the 9:16 MP4 is byte-identical (181,605 bytes, sha256 `0d73211fc8d88f0acab265be4201565f5bc593ab4f3d391e1c3632e9c54dde80`).

## P1-2 — print leak (a)

1. With the reframed result on screen at remain 0, print or emulate `media: print`.
2. Guard text “Today’s trial uses are used up. Get a $1 day pass…” appears (price is correct).
3. Download video, Save to Google Drive, Save to my cloud storage, New, and Share this tool remain visible. See `evidence/print-after-reframe-0.jpg`.

## Custom even rounding and typo set

1. Drop a clip, click Custom size.
2. Type 321 and 241: the result line is “Result: 322 x 242” and Reframe is enabled. After a run, ffprobe is 322×242 yuv420p.
3. Type the typo set into both fields: 4.200, 1e9, 10-20, 49,99, -1, 7.5. The button stays disabled. 1e9 shows the 3840-pixel ceiling; the others show the 64-pixel floor (`10-20` / `49,99` are treated as 0).
4. 63×63 becomes “Result: 64 x 64” with no alert and the button enabled.

## Fit modes

1. 1:1 + Fit with bars → 1080×1080, DAR 1:1, bars note, audio kept.
2. Portrait 240×320 + 16:9 + blur → 1920×1080, DAR 16:9.
3. 4:5 + Fill and crop, arrow-nudge the window → 1080×1350, DAR 4:5, crop note.
