Sent: 2026-12-06 11:18 ET

# Test cases — #252 Reverse Video

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional, 10/day, $1, $4.99. `usage.check` confirms. PASS |
| 2 | Typo set | N/A (no number input; 480p checkbox only) |
| 3 | Reverse at remain 0 | Playable reversed result + “Video reversed” toast; remain stays 0. Item (c) P1 |
| 4 | Download at 0 | Cap dialog, no file, no `usage.log`. Download gate PASS; does not cancel P1-1 |
| 5 | Print at 0 | Guard text $1 correct (b OK); Download / Drive / cloud / New / Share still visible (a P1) |
| 6 | Audio reversed with picture | 440 Hz then 880 Hz becomes 880 Hz then 440 Hz; PCM corr vs reversed source = 1.0. Matches FAQ/blog claim. PASS |
| 7 | Frame order | First/last frame md5 swap is pixel-identical (red↔blue). PASS |
| 8 | Duration / fps (CFR) | 60 frames, 30 fps, video duration 2.000 s preserved (container 2.020 s). PASS |
| 9 | 480p option | 1280×720 → 854×480, 30 fps, 30 frames. SAR 1280:1281 (P3). PASS with nit |
| 10 | WebM / MOV | Both become MP4 h264+aac; playable. PASS |
| 11 | Silent clip | Reversed; no audio stream added; 10 fps / 20 frames / 2.000 s kept. PASS |
| 12 | VFR input | 45 frames / 2.867 s → 89 frames / 2.967 s CFR 30. Duration not preserved. P2 |
| 13 | Short 3-frame | 3 frames in and out; video 0.100 s. PASS |
| 14 | Fake / not-a-video | Text rejected; fake.mp4 “No picture was found.” PASS |
| 15 | Reset | File, 480p checkbox, and preview cleared. PASS |
| 16 | Boomerang / loop | Not offered; FAQ/blog say Reverse then Merge Videos. N/A |
| 17 | Duration cap message | Source-reviewed (700 MB budget, 150 pieces, ~16 s at 720p30); not live-hit. P3 / noted |
| 18 | Quick Buy | Day Pass $1, email only. PASS |
| 19 | Mobile 320/360/390 | Slight overflow at 320/360; 390 flush; buttons 36 px tall. P2 |
| 20 | axe | 0 violations. PASS |
| 21 | Locales | Trial strip translated; H1/blurb/drop English; ar 404; ja canonical → English; en hreflang only en/es/x-default. P2 |
| 22 | Firefox byte parity | Identical 36,023-byte MP4, same sha256. PASS |
| 23 | SEO / blog / YouTube | Canonical + incomplete English hreflang; blog accurate (Professional, 10, $1, $4.99, 50/200 MB, 480p, pieces, Merge loop); walkthrough strip uses banned wording and description omits $ prices. 12 FAIL |
| 24 | Charging | Drops do not log (gateAtDownload). Encode is not gated (P1). Download is gated and does not log at 0. |
| 25 | False toasts | No false success on fake/non-video. A leftover “Video reversed” toast stayed after a later rejection (P3). |
