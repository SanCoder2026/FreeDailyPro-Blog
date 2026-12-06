Sent: 2026-12-06 11:18 ET

# REPRODUCE — #252 Reverse Video

Guest only. Do not sign in, do not pay, do not click ads. Times are America/New_York.

URL: https://www.freedailypro.com/tool/reverse-video

## P1-1 item (c) — playable reversed result at remain 0

1. Open the URL at “0 remaining today.”
2. Drop `corpus/red-then-blue-2s.mp4` (1 s red + 440 Hz, then 1 s blue + 880 Hz).
3. Leave the 480p box unchecked. Click Reverse.
4. A “Video reversed” toast appears and a playable 2.02 s 320×240 result player is shown, with Download video / New. Remain stays 0.
5. Click Download video: the “WE VALUE YOUR USAGE” dialog appears ($4.99 / $1). No file is saved. Remain stays 0.

Same in Firefox; the reversed MP4 is byte-identical (36,023 bytes, sha256 `fae208df20fa0196518f3699f255078f93b59b6862a3e39c5ba2aa2e8b904262`).

ffprobe of the in-page blob (not an official Download): h264 320×240, 30 fps, 60 frames, video duration 2.000 s, AAC audio present. First output frame is pixel-identical to the source last frame (blue); last output frame is pixel-identical to the source first frame (red). First 0.4 s of audio is 880 Hz; last 0.4 s is 440 Hz. PCM correlation vs time-reversed source is 1.0.

## P1-2 — print leak (a)

1. With the reversed result on screen at remain 0, print or emulate `media: print`.
2. Guard text “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.” appears (price is correct).
3. Download video, Save to Google Drive, Save to my cloud storage, New, and Share this tool remain visible. See `evidence/print-after-reverse-0.jpg`.

## 480p / silent / formats / Reset / fake

1. Drop `corpus/green-720p-1s.mp4`, tick “Shrink to 480p so a longer clip fits in memory”, click Reverse: 854×480, 30 fps, 30 frames.
2. Drop `corpus/silent-2s.mp4` and click Reverse: playable 2.000 s result, no audio stream.
3. WebM and MOV inputs produce an MP4 result. A 3-frame clip stays 3 frames.
4. Drop `corpus/not-a-video.txt`: toast “isn't a video file”; the file is not accepted.
5. Drop `corpus/fake.mp4` and click Reverse (or wait for the probe): “No picture was found in this file. Is it really a video?”
6. Drop a real clip, optionally tick 480p, click Reset: the file, checkbox, and action row are gone.

## VFR (P2)

Drop `corpus/vfr-2s.mp4` (2.866666 s, 45 frames, VFR) and click Reverse. The result is CFR 30 fps, 2.966667 s, 89 frames. Duration and frame count are not preserved.

The memory-cap message was not live-hit (would need a much longer clip). Do not spend a use on a huge file after the gate is added just to see that message; the copy is in `planReverse` / FAQ / blog.
