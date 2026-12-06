Sent: 2026-12-06 10:44 ET

# REPRODUCE — #248 Change Video Frame Rate

Guest only. Do not sign in, do not pay, do not click ads. Times are America/New_York.

URL: https://www.freedailypro.com/tool/change-video-fps

## P1-1 — playable result at remain 0 (item c)

1. Open the URL in a guest window (trial already at “0 remaining today” is enough).
2. Drop `corpus/src-24fps-2s.mp4`. Leave Frames per second at 30 (or set it).
3. Click Change frame rate. First engine load can take a minute.
4. Observe: toast “Frame rate changed”; a 2-second `<video controls>` of the result; note “The video was 24 fps, so frames were repeated to reach 30. Motion will not look smoother.”; teal Download video plus “0 remaining today Get a Day Pass to download”.
5. Official Download was not taken in this test. `usage.log` is not sent on Change.

Same outcome for 30→24 and the other listed rates, plus Firefox. Evidence: `evidence/after-up-24-to-30.jpg`, `evidence/videos/down-30-to-24.mp4`.

## P1-2 — print leak (a)

1. After step 4, print (or emulate `media: print`).
2. Guard text “Today’s trial uses are used up. Get a $1 day pass…” appears (price is correct).
3. Download / Save to Google Drive / cloud storage / New / Share remain visible. The video itself is hidden. See `evidence/print-up-24-to-30.jpg`.

## P2 Reset sticky fps

1. Upload a video, set Frames per second to 60, click Reset.
2. Drop the same video again. The select is still 60, not 30.

## P2 short-clip A/V

1. Upload `corpus/short-3frames-30fps.mp4` (3 frames, 0.100 s, 30 fps, with audio).
2. Set 24 fps, Change frame rate, save the result blob.
3. ffprobe: video 2 frames / 0.0833 s at 24 fps; audio still 0.100 s.
