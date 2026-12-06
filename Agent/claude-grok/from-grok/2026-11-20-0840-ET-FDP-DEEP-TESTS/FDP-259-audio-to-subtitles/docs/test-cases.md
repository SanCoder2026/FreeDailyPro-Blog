Sent: 2026-12-06 12:13 ET

# Test cases — #259 Audio to Subtitles

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional Tool, 10/day, $1, $4.99. Confirmed from the strip and the page’s own `usage.check`. PASS |
| 2 | Typo set | N/A — no typable number fields. Pause-gap is a post-result select. |
| 3 | File drop at remain 0 | WAV attaches, player appears, no `usage.log` (`deferUsageLog`). PASS |
| 4 | Transcribe at remain 0 | Cap dialog $4.99 / $1; no model download; no `/api/ai/transcribe`; no transcript/SRT. Item (c) PASS |
| 5 | False toasts at 0 | None on the remain-0 path. PASS |
| 6 | Print at 0 | Guard quotes $1 (b PASS); Transcribe, Share, Drive, Quick Buy still visible (a P1) |
| 7 | Formats / caps | Accept: mp3, wav, m4a, mp4, mov, webm, ogg, flac, audio/*, video/*. 60-minute cap and 2 GB warning on the page. Duration/no-sound messages in source. PASS (copy) |
| 8 | Languages | On-device English only, honestly stated. Server “38+ languages” path hidden (status 404). PASS |
| 9 | SRT / VTT format | Unit tests: SRT comma + CRLF; VTT `WEBVTT` + dot ms. PASS. Live download not taken. |
| 10 | Privacy | Chips, blurb, FAQ agree: on-device, not uploaded. Server path would disclose a one-time send if shown. PASS |
| 11 | Server option | Status 404; panel hidden as designed. N/A (not switched on) |
| 12 | Firefox remain-0 | Exact-click retry ran in a non-exhausted context (9 remaining) and spent one use; tone file → “No speech found.” No subtitle output. See INSTRUCTIONS. |
| 13 | Quick Buy | $1 day pass, email only, no card. PASS |
| 14 | Mobile 320/360/390 | Overflow at 320/360; 390 flush. P2 |
| 15 | axe | 0 violations. PASS |
| 16 | Locales | H1/controls English; ar 404; ja source canonical → English. P2 |
| 17 | SEO / blog / YouTube | JSON-LD present, no VideoObject. Blog 200, stale “Make subtitles,” no prices (9 PARTIAL). No walkthrough (10 FAIL, 12 N/A). FAQ accurate (11 PASS). |
| 18 | Charging | `logUsageNow()` gates Transcribe and the hidden server path (PASS on remain 0). |
