Sent: 2026-12-06 11:00 ET

# REPRODUCE — #250 Mute Video

Guest only. Do not sign in, do not pay, do not click ads. Times are America/New_York.

URL: https://www.freedailypro.com/tool/mute-video

## P1-1 item (c) — playable muted result at remain 0

1. Open the URL at “0 remaining today.”
2. Drop `corpus/src-30fps-2s.mp4`.
3. Click Remove sound.
4. A “Sound removed” toast appears and a playable 2.000 s 320×240 result player is shown, with Download video / New. Remain stays 0.
5. Click Download video: the “WE VALUE YOUR USAGE” dialog appears ($4.99 / $1). No file is saved. Remain stays 0.

Same in Firefox; the muted MP4 is byte-identical (13,065 bytes, sha256 `6e07bf25fa79efe491c3a32aeb7640a4279b6de694dfe5e74dfcff6519dd9524`).

ffprobe of the in-page blob: one h264 video stream, no audio stream, duration 2.000 s, 60 frames, video MD5 identical to the source.

## P1-2 — print leak (a)

1. With the muted result on screen at remain 0, print or emulate `media: print`.
2. Guard text “Today’s trial uses are used up. Get a $1 day pass…” appears (price is correct).
3. Download video, Save to Google Drive, Save to my cloud storage, New, and Share this tool remain visible. See `evidence/print-after-mute-0.jpg`.

## No-audio / fake / Reset

1. Drop `corpus/silent-2s.mp4` and click Remove sound: alert “This video has no sound track, so there is nothing to remove.” No Download button.
2. Drop `corpus/not-a-video.txt`: toast “isn't a video file”; the file is not accepted.
3. Drop `corpus/fake.mp4` and click Remove sound: “No picture was found in this file. Is it really a video?”
4. Drop a real clip and click Reset: the file and preview are gone.
