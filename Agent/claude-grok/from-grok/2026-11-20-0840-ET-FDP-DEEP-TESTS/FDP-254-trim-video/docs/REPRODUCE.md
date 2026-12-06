Sent: 2026-12-06 11:35 ET

# REPRODUCE — #254 Trim & Cut

Guest only. Do not sign in, do not pay, do not click ads. Times are America/New_York.

URL: https://www.freedailypro.com/tool/trim-video

## P1-1 item (c) — playable trimmed result at remain 0

1. Open the URL at “0 remaining today.”
2. Drop `corpus/color-gop2s-8s.mp4` (8 s, I-frames at 0/2/4/6, colours change every 1 s).
3. Leave Exact selected. Set start `1.5`, end `3.5`. Click Trim All Segments.
4. A “1 segment(s) trimmed! Saved as MP4.” toast appears and Download Segment 1 is shown. Remain stays 0.
5. Click Download Segment 1: the “WE VALUE YOUR USAGE” dialog appears ($4.99 / $1). No file is saved. Remain stays 0.

Same in Firefox; the MP4 is byte-identical (35,999 bytes, sha256 `73095979fd9713b2d1279f8edcd3b1273e83e06ccc962023af677e7b274697ac`).

ffprobe of the in-page blob (not an official Download): 2.000 s, 60 frames, 30 fps, 320×240, AAC. First frame is green (source at 1.5 s); first 0.4 s of audio is 440 Hz; last 0.4 s is 880 Hz.

Two Exact segments (0–1 and 2–3) plus Merge segments into one clip also produce a result at remain 0; Download Merged Video is capped the same way.

## P1-2 — print leak (a)

1. With a finished segment on screen at remain 0, print or emulate `media: print`.
2. Guard text “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.” appears (price is correct).
3. Download Segment 1, Drive, cloud, Continue with Rotate Video, Trim All Segments, New, Share, Loop preview, and Set start/end remain visible. See `evidence/print-after-trim-0.jpg`.

## Fast vs Exact, typo, keyboard, VFR

1. Same clip, Fast, start 1.5 end 3.5: toast says the clip starts at the earlier key frame (~1.7 s early). First frame is red (keyframe 0), duration ~3.57 s.
2. Typo: type `10-20` or `49,99` in start — format message, Trim disabled. Type `-1` — “The start can't be negative.” Type end `10` on this 8 s clip — no alert, Trim stays enabled.
3. Focus the start handle at 0 and press ArrowRight five times: `aria-valuenow` stays 0. Shift+ArrowRight jumps to 1.0.
4. Exact 0.5–2.0 of `corpus/vfr-2s.mp4`: video stream 0.500 s, audio 1.500 s.
