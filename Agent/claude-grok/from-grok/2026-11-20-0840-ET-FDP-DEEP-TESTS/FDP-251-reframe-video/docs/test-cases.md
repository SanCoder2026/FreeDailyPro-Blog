Sent: 2026-12-06 11:10 ET

# Test cases — #251 Reframe & Resize Video

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional, 10/day, $1, $4.99. `usage.check` confirms. PASS |
| 2 | Typo set on custom W/H | 4.200, 1e9, 10-20, 49,99, -1, 7.5 all disable Reframe. 1e9 hits the 3840 ceiling; others hit the 64 floor (`10-20` / `49,99` coerced to 0). PARTIAL (see P2-3) |
| 3 | Reframe at remain 0 | Playable 1080×1920 result + “Video reframed” toast; remain stays 0. Item (c) P1 |
| 4 | Download at 0 | Cap dialog, no file, no `usage.log`. Download gate PASS; does not cancel P1-1 |
| 5 | Print at 0 | Guard text $1 correct (b OK); Download / Drive / cloud / New / Share still visible (a P1) |
| 6 | 9:16 blur | 1080×1920, SAR 1:1, DAR 9:16, 2.000 s, AAC kept. PASS |
| 7 | 1:1 bars | 1080×1080, DAR 1:1, bars note, AAC kept. PASS |
| 8 | 16:9 from portrait | 1920×1080, DAR 16:9, blur note. PASS |
| 9 | 4:5 fill-and-crop + arrow nudge | 1080×1350, DAR 4:5, 25 fps kept, crop note. PASS |
| 10 | Custom / odd 321×241 | UI “Result: 322 x 242”; ffprobe 322×242 yuv420p, audio kept. PASS |
| 11 | Size caps | 3841 blocked; 3840×2162 “larger than 4K” blocked; 3840×2160 and 1920×1920 show the >1080p warning. 63 snaps to 64 with no alert. PARTIAL |
| 12 | Audio preserved / silent | Voiced clips keep AAC duration; silent clip has no audio stream. PASS |
| 13 | Fake / not-a-video | Text rejected; fake MP4 errors, no result. PASS |
| 14 | Reset | File and preview cleared. PASS |
| 15 | Quick Buy | Day Pass $1, email only. PASS |
| 16 | Mobile 320/360/390 | Slight overflow at 320/360; 390 flush; primary actions 36 px. P2 |
| 17 | axe | 0 violations. PASS |
| 18 | Locales | Trial strip translated; H1/blurb English; ar 404; ja/zh/ko/id canonical → English. P2 |
| 19 | Firefox byte parity | Identical 181,605-byte 9:16 MP4, same sha256. PASS |
| 20 | SEO / blog / YouTube | Canonical + rich hreflang; title missing site name; no VideoObject; no dedicated blog; no walkthrough. 9 FAIL, 10 FAIL, 12 N/A |
| 21 | Charging | Drops do not log (gateAtDownload). Encode is not gated (P1). Download is gated and does not log at 0. |
| 22 | JS share | Not VideoEditTool. Shares `reframe` / `ReframePanel` / `CropBox` / `cropMath` / `useMediaJob` with #245. PASS (comparison) |
