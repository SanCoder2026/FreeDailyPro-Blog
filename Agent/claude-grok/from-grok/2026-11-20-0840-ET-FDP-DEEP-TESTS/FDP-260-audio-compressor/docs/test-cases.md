Sent: 2026-12-06 12:19 ET

# Test cases — #260 Audio Compressor

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional Tool, 10/day, $1, $4.99. Confirmed from the strip and the page’s own `usage.check`. Premium $3 / $9.99 not on this page. PASS |
| 2 | Typo set (Target size MB) | `4.200` and `7.5` accepted; `1e9` and `-1` accepted (no upper bound / min not enforced); `10-20` and `49,99` rejected by `type=number`. Compress not clicked with typo values. P2 |
| 3 | File drop at remain 0 | WAV attaches, modes and Compress Audio appear, no `usage.log`. PASS |
| 4 | Compress at remain 0 | ffmpeg runs; full 5.040 s stereo MP3 preview (202,605 bytes, 320 kbps, 79% smaller); Download visible; no `usage.log`; strip stays at 0. Item (c) P1 |
| 5 | Official Download | Visible after the remain-0 run. Not taken (keep-min). |
| 6 | Print at 0 | Guard quotes $1 (b PASS); Compress Audio, Reset, Share, YouTube play control still visible (a P1) |
| 7 | Formats / caps / claims | In: `audio/*` (WAV used). Out: always MP3 (FAQ honest). Modes Medium / Strong / Manual 32–256 / Target size / mono. Guest 50 MB, Pro 200 MB, drop zone 500 MB (P2). Test WAV 960,078 → 202,605 bytes (79%), toast explained lossless source vs the 25% Medium label. |
| 8 | Firefox | Strip read 10 remaining; Compress not clicked (spend-no-uses). Not a remain-0 result. |
| 9 | Quick Buy | $1 day pass, email only, no card. PASS |
| 10 | Mobile 320/360/390 | Overflow at 320/360; 390 flush. P2 |
| 11 | axe | 0 violations. PASS |
| 12 | Locales | H1 translated; blurb/drop English leftovers; ar 404; ja source canonical historically English, hydrated `/ja/…`. P2 |
| 13 | SEO / blog / YouTube | JSON-LD present including VideoObject. Blog 200, current modes, no prices (9 PARTIAL). Walkthrough exists (10 PASS) but stale UI and “free” wording (12 PARTIAL). FAQ accurate (11 PASS). |
| 14 | Charging | No pre-ffmpeg `logUsageNow()`. Item (c) P1. Uses spent: 0. |
| 15 | Privacy | Chips, blurb, and FAQ agree: in-browser, not uploaded. PASS |
