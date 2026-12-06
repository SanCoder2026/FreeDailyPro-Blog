Sent: 2026-12-06 11:00 ET

# Test cases — #250 Mute Video

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional, 10/day, $1, $4.99. `usage.check` confirms. PASS |
| 2 | Typo set | N/A (no number input) |
| 3 | Remove sound at remain 0 | Playable muted result + “Sound removed” toast; remain stays 0. Item (c) P1 |
| 4 | Download at 0 | Cap dialog, no file, no `usage.log`. Download gate PASS; does not cancel P1-1 |
| 5 | Print at 0 | Guard text $1 correct (b OK); Download / Drive / cloud / New / Share still visible (a P1) |
| 6 | Full mute, audio removed not silenced | ffprobe: no audio stream; video MD5 matches source. PASS |
| 7 | Stream-copy MP4 | h264 High, 320×240, 30 fps, 2.000 s, 60 frames unchanged. PASS |
| 8 | WebM | Stays WebM, vp9 copied, opus dropped, video MD5 matches. PASS |
| 9 | MOV | Remuxed to MP4, h264 copied, video MD5 matches. PASS |
| 10 | Dual audio tracks | Both eng and spa dropped; video MD5 matches. PASS |
| 11 | Partial / time-range mute | Not offered. N/A |
| 12 | Video with no audio | Alert, no result. PASS |
| 13 | Short clip (3 frames) | 0.100 s, 3 frames, no audio, video MD5 matches. PASS |
| 14 | Fake / not-a-video | Text rejected; fake.mp4 “No picture was found.” PASS |
| 15 | Reset | File and preview cleared. PASS |
| 16 | Quick Buy | Day Pass $1, email only. PASS |
| 17 | Mobile 320/360/390 | Slight overflow at 320/360; 390 flush; buttons 36 px tall. P2 |
| 18 | axe | 0 violations. PASS |
| 19 | Locales | Trial strip translated; H1/blurb/drop English; ar 404; ja/zh/ko/id canonical → English. P2 |
| 20 | Firefox byte parity | Identical 13,065-byte MP4, same sha256. PASS |
| 21 | SEO / blog / YouTube | Canonical + rich hreflang + VideoObject; blog accurate (Professional, 10, $1, $4.99, 50/200 MB); walkthrough strip uses banned wording and description omits $ prices. 12 PARTIAL/FAIL |
| 22 | Charging | Drops do not log (gateAtDownload). Encode is not gated (P1). Download is gated and does not log at 0. |
