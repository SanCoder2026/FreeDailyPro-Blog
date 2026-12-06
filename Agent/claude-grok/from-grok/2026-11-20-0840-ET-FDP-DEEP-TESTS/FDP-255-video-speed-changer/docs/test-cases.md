Sent: 2026-12-06 11:45 ET

# Test cases — #255 Video Speed Changer

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional, 10/day, $1, $4.99. `usage.check` confirms. PASS |
| 2 | Typo / range | No typable speed field (N/A for `10-20` / `49,99` as typed tokens). Range min 0.25 max 4 step 0.05 clamps `4.200` / `1e9` / `7.5` / `16` to 4× and `0` / `0.1` / `-1` to 0.25×. `0.25` and `4` accepted. |
| 3 | Presets + custom | 0.25 / 0.5 / 3 / 4 presets and slider 1.75× all produce a result. PASS |
| 4 | Change speed at remain 0 | Playable result + “Speed changed” toast; remain stays 0. Item (c) P1 |
| 5 | Download at 0 | Cap dialog, no file, no `usage.log`. Download gate PASS; does not cancel P1-1 |
| 6 | Print at 0 | Guard text $1 correct (b OK); Download / Drive / cloud / New / Share still visible (a P1) |
| 7 | Pitch kept | 440 Hz at 0.25×, 0.5×, 1.75×, 2×, 3×, 4×. PASS |
| 8 | Duration = source / speed | Video frame counts exact (240 / 120 / 30 / 20 / 15). Slight AAC pad on some containers (2× = 1.020 s). PASS |
| 9 | fps on slow-mo | Output stays 30 fps (not 7.5). Colour-block 0.25×: 9 unique hashes unchanged, runs ×4. Frame hold, not interpolation. PASS |
| 10 | atempo chain | 3× and 4× stay 440 Hz (chain beyond a single 0.5–2 step). PASS |
| 11 | Silent 2× | 1.000 s, 10 frames at 10 fps, no audio. PASS |
| 12 | VFR 2× | Converted to CFR at rounded fps (16); video 1.4375 s / 23 frames, audio 1.020 s (source already had 2.867 s video vs 2.000 s audio). Noted, not a new desync. |
| 13 | WebM / MOV 2× | MP4, 15 frames at 30 fps, ~0.52 s of a 1 s source. PASS |
| 14 | Fake / not-a-video | Text rejected on drop; fake.mp4: “No picture was found…”, no Download. PASS |
| 15 | Reset | File cleared. PASS |
| 16 | Firefox byte parity | 2× identical to Chromium (20,605 bytes). PASS |
| 17 | Mobile 320/360/390 | Overflow at 320/360; 390 flush. P2 |
| 18 | axe | 0 violations. PASS |
| 19 | Locales | H1 and blurb stay English; ar 404; ja source canonical → English. P2 |
| 20 | SEO / blog / YouTube | JSON-LD present in the document source. No blog (9 FAIL). Walkthrough `kJRTfIjQrFA` matches the UI and shows $1 / $4.99 on screen; description omits the prices (12 PARTIAL). FAQ accurate (11 PASS). |
| 21 | Charging | Drops do not log (gateAtDownload). Change speed is not gated (P1). Download is gated and does not log at 0. |
| 22 | Trial strip | 10/day, 0 remaining, $1 and $4.99 Quick Buy visible on the live page. |
