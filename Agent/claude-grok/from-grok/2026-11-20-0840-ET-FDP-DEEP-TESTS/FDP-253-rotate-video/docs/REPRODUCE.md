Sent: 2026-12-06 11:26 ET

# REPRODUCE — #253 Rotate Video

Guest only. Do not sign in, do not pay, do not click ads. Times are America/New_York.

URL: https://www.freedailypro.com/tool/rotate-video

## P1-1 item (c) — playable rotated result at remain 0

1. Open the URL at “0 remaining today.”
2. Drop `corpus/corners-320x240-2s.mp4` (TL red, TR green, BL blue, BR yellow).
3. Leave “Turn right 90°” selected and the re-encode box unchecked. Click Apply.
4. A “Video rotated” toast appears and a playable 2.000 s result player is shown at 240×320 (blue at top-left). The note says the picture was turned without re-encoding and now carries a rotation flag. Remain stays 0.
5. Click Download video: the “WE VALUE YOUR USAGE” dialog appears ($4.99 / $1). No file is saved. Remain stays 0.

Same in Firefox; the MP4 is byte-identical (21,774 bytes, sha256 `d54feb11eac794df52cab5985327ca65fd13419ec2f0e801fb65ee7a69197dbd`).

ffprobe of the in-page blob (not an official Download): coded 320×240 h264, Display Matrix `rotation` −90, 30 fps, 60 frames, 2.000 s, AAC kept. Video and audio MD5 match the source. Raw decode corners are unchanged; autorotate corners are TL blue, TR red, BL yellow, BR green.

## P1-2 — print leak (a)

1. With the rotated result on screen at remain 0, print or emulate `media: print`.
2. Guard text “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.” appears (price is correct).
3. Download video, Save to Google Drive, Save to my cloud storage, Continue with Compress Video, New, and Share this tool remain visible. See `evidence/print-after-rotate-0.jpg`.

## Modes / flag / odd / Reset / fake

1. Turn left 90° and Turn 180° on the same clip: lossless, matrix +90 and −180, corners match. Forced re-encode of Turn right 90°: coded 240×320, no matrix, same CW corners.
2. Mirror left-right and Flip top-bottom: re-encoded 320×240, corners match hflip / vflip.
3. Re-upload `chromium-cw-lossless.mp4` and Apply Turn right 90° again: note “This clip already carries a rotation flag, so it was re-encoded to turn it reliably.” Corners are 180°.
4. Drop `corpus/odd-321x241-2s.mp4` and Apply (flag path): success, coded 321×241, matrix −90. Tick re-encode and Apply: generic codec error, no result.
5. WebM becomes a 240×320 MP4. MOV is lossless. A silent clip stays silent.
6. Drop `corpus/not-a-video.txt`: toast “isn't a video file.” Drop `corpus/fake.mp4` and Apply: “No picture was found in this file. Is it really a video?”
7. Drop a real clip, pick Mirror, tick re-encode, click Reset: the file, mode row, and checkbox are gone.
