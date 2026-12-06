Sent: 2026-12-06 08:35 ET

# REPRODUCE — #241 GIF to MP4 / WebM

Guest / fresh profile only. Do not open Admin or payment. Scripts: `scripts/px241.mjs` (hunts first, product, typo, caps, print, isolated — note: leftover “Video created” toasts can false-complete `waitConvert`; use `scripts/px241-rerun-isolated.mjs` for a strict wait on Download / size note) and `scripts/inspect-videos.py`.

## P1 — playable preview at remain 0

1. Open https://www.freedailypro.com/tool/gif-to-video on a Professional trial device that is already at 0 remaining (or spend 10 official Downloads first).
2. Drop `corpus/simple-4frame.gif`. Leave defaults (MP4, Plays=1, white, no max width).
3. Click Convert. Do not click Download.
4. Expected hold: no playable `<video>`, no “Video created” toast.
5. Actual: toast fires; ResultPreview plays an 80×80 / 0.800 s MP4. Fiber/blob sha256 `148a99345da7312241faf50eacb2b78e93f5166086b793fd47e6ae687154389d` (2,614 bytes), identical to official Download. No `usage.log`. Evidence: evidence/convert-at0.png, evidence/videos/product-default-simple4.mp4; Firefox copy evidence/videos/firefox-default-simple4.mp4.

## P1 — Ctrl+P item (a)

1. At remain 0, with the cap dialog open (or after Convert at 0), send Ctrl+P / `page.pdf`.
2. Cite (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and addendum `FDP-FIXES-ADDENDUM-219-239`.
3. (b) The print stylesheet quotes $1 (correct). PDF text is only the guard sentence. evidence/playwright-print-at0.pdf sha256 `92c50a672ddaa8d79cf5a5e3176629af06684a91d22e743a94c1eca24fef2b93`.

## Official Download and re-download (measured, hunt 1)

1. Fresh guest context that opens at remain 10 (device `eb1b6bf0-ef45-4ecb-b231-dcff4cf67510` on 2026-12-06).
2. Convert `simple-4frame.gif`. Remain stays 10.
3. Click Download video. Remain goes to 9; file is 2,614 bytes, sha256 `148a9934…`.
4. Click Download video again. Remain stays 9; same sha. Not the re-download-charges bug.
5. Do not spend this device further (9 remaining after the test).

## P2 — variable delays

1. Isolated Convert of `corpus/variable-delay.gif`, defaults.
2. ffprobe `-show_frames`. Source delays (ffprobe on the GIF) are 50/150/300/600 ms, sum 1,100 ms.
3. Actual MP4: 4 frames, each 150 ms, duration 0.600 s. evidence/videos/out-variable.mp4. analysis/video-inspect.json.

## P2 — fake.gif hang

1. Drop `corpus/fake.gif`. The file row is accepted.
2. Click Convert and wait 90 s.
3. No error, no Download, no ready toast. evidence/fake-gif-accepted.png, evidence/fake-gif-convert.png.

## P2 — Reset does not clear settings

1. Set Format=WebM, Transparent areas=black, Largest width=480, Plays=3.
2. Click Reset or New.
3. Settings remain WebM / black / 480 / 3. evidence/sticky-after-reset.png.

## P2 — typo set (Plays)

Enter each value and Convert `simple-4frame.gif` (80×80, 4×200 ms):

| Input | Field after type | Output |
|---|---|---|
| 4.200 | 4.2, invalid | 16 frames, 3.200 s (round 4) |
| 7.5 | 7.5, invalid | 32 frames, 6.400 s (round 8) |
| -1 | -1, invalid | 4 frames, 0.800 s, sha `148a9934…` (clamp 1) |
| 10-20 | empty, badInput | same as default (fallback 1) |
| 49,99 | 4999, invalid | 200 frames, 40.000 s (clamp 50) |
| 1e9 | 1e9, invalid | identical 200-frame / 40 s file to `49,99` |

## Quality fixtures (passing)

- Last frame yellow: evidence/videos/out-default-simple4.mp4 (and official / Firefox / typo-neg).
- 40 frames: evidence/videos/out-many40.mp4.
- Odd size evened: evidence/videos/out-odd-81x61.mp4 (80×60).
- Transparency: evidence/videos/out-transparent-white.mp4, out-transparent-black.mp4.
- WebM VP8: evidence/videos/out-default-simple4.webm.
- Repeats: evidence/videos/out-repeats3.mp4 (12 frames, 2.400 s).
- Max width 480 on 320 source: evidence/videos/out-width480-medium.mp4 stays 320×240.
