Sent: 2026-12-06 11:45 ET

# REPRODUCE — #255 Video Speed Changer

Guest only. Do not sign in, do not pay, do not click ads. Times are America/New_York.

URL: https://www.freedailypro.com/tool/video-speed-changer

## P1-1 item (c) — playable sped-up result at remain 0

1. Open the URL at “0 remaining today.”
2. Drop `corpus/tone-2s-440hz.mp4` (2.000 s, 30 fps, 60 frames, 440 Hz tone).
3. Leave the default 2× preset (or click 2×). Click Change speed.
4. A “Speed changed” toast appears and Download video is shown. Remain stays 0.
5. Click Download video: the “WE VALUE YOUR USAGE” dialog appears ($4.99 / $1). No file is saved. Remain stays 0.

Same in Firefox; the MP4 is byte-identical (20,605 bytes, sha256 `fbc0bcfe649b1714bf2045fe96ae04072f08edb8b889a86ad597fe52a1650c7a`).

ffprobe of the in-page blob (not an official Download): container 1.020 s, 30 video frames at 30 fps, AAC, first 0.35 s still 440 Hz.

## P1-2 — print leak (a)

1. With a finished result on screen at remain 0, print or emulate `media: print`.
2. Guard text “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.” appears (price is correct).
3. Download video, Drive, cloud, New and Share remain visible. See `evidence/print-after-speed-0.jpg`.

## Pitch, duration, slow-mo holds

1. 0.25× of the same 440 Hz clip: 8.000 s, 240 frames, 30 fps, 440 Hz throughout.
2. 4×: 15 frames at 30 fps (0.5 s of picture), 440 Hz. 3×: 20 frames, 440 Hz (`atempo=2,atempo=1.5`).
3. 0.25× of `corpus/colors-2s.mp4` (eight colours, 60 frames, 9 unique hashes): 240 frames, still 9 unique hashes, each colour run exactly 4× as long. No interpolated frames.

## Blog 404

`https://www.freedailypro.com/blog/video-speed-changer` returns 404.
