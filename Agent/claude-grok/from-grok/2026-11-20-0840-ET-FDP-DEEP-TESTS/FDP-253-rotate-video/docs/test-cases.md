Sent: 2026-12-06 11:26 ET

# Test cases — #253 Rotate Video

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional, 10/day, $1, $4.99. `usage.check` confirms. PASS |
| 2 | Typo set | N/A (no number input; mode buttons + re-encode checkbox only) |
| 3 | Apply CW at remain 0 | Playable 240×320 result + “Video rotated” toast + flag note; remain stays 0. Item (c) P1 |
| 4 | Download at 0 | Cap dialog, no file, no `usage.log`. Download gate PASS; does not cancel P1-1 |
| 5 | Print at 0 | Guard text $1 correct (b OK); Download / Drive / cloud / Compress / New / Share still visible (a P1) |
| 6 | 90 CW lossless | Coded 320×240, matrix −90, video+audio MD5 = source, AUTO corners TL blue / TR red / BL yellow / BR green. PASS |
| 7 | 90 CCW lossless | Matrix +90, AUTO corners TL green / TR yellow / BL red / BR blue. PASS |
| 8 | 180 lossless | Matrix −180, AUTO corners TL yellow / TR blue / BL green / BR red. PASS |
| 9 | Forced re-encode CW | Coded 240×320, no matrix, same CW corners; audio MD5 still matches. PASS |
| 10 | Mirror left-right / Flip top-bottom | 320×240, corners match hflip / vflip. PASS |
| 11 | Input that already has a rotate flag | Re-encoded, compounded to 180°, note about the existing flag. PASS |
| 12 | Odd 321×241 flag path | Lossless, coded 321×241 yuv444p kept, matrix −90. PASS |
| 13 | Odd 321×241 forced re-encode | Generic codec error, no result. P2 |
| 14 | WebM / MOV | WebM → MP4 240×320 re-encode; MOV lossless, video+audio MD5 match, matrix −90. PASS |
| 15 | Silent clip | No audio stream added; video MD5 match; matrix −90; 10 fps / 20 frames / 2.000 s kept. PASS |
| 16 | Duration / fps | 60 frames, 30 fps, 2.000 s preserved on the corner clip. PASS |
| 17 | Fake / not-a-video | Text rejected; fake.mp4 “No picture was found.” PASS |
| 18 | Reset | File, mode row, and re-encode checkbox cleared. PASS |
| 19 | Quick Buy | Day Pass $1, email only. PASS |
| 20 | Mobile 320/360/390 | Slight overflow at 320/360; 390 flush; buttons 36 px tall. P2 |
| 21 | axe | 2 serious (`aria-hidden-focus`, `color-contrast`). P2 |
| 22 | Locales | Trial strip translated; H1/blurb/drop English; ar 404; ja canonical → English. P2 |
| 23 | Firefox byte parity | CW lossless and flipH each identical to Chromium. PASS |
| 24 | SEO / blog / YouTube | Hydrated JSON-LD + FAQPage + VideoObject; blog accurate; FAQ quality answer stale; walkthrough About and strip wording stale. 11/12 FAIL |
| 25 | Charging | Drops do not log (gateAtDownload). Encode is not gated (P1). Download is gated and does not log at 0. |
