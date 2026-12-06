Sent: 2026-12-06 12:08 ET

# Test cases — #258 Text to Speech

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional Tool, 10/day, $1, $4.99. Confirmed from the strip and the page’s own `usage.check`. PASS |
| 2 | Typo set | N/A — Speed slider only (0.5–2). No pitch field. Home/End clamp. |
| 3 | Create audio at remain 0 | Cap dialog $4.99 / $1; no player; no `speech.synthesize`; no `usage.log`. Item (c) PASS |
| 4 | False toasts | None at 0. PASS |
| 5 | Print at 0 | Guard quotes $1 (b PASS); Create audio, Quick Buy, Share still visible (a P1) |
| 6 | Voice list | 13 English US/UK voices, all enabled. No neural/standard label. “English only for now” matches. PASS (honesty) / P2 (stale four-voice copy) |
| 7 | Devanagari / Arabic / CJK | Not offered and not claimed. N/A vs the page’s own claim |
| 8 | Character limit | 3,001 disables Create and shows the shorten/parts message. PASS |
| 9 | MP3 vs WAV / ffprobe | Not exercised (remain 0, no uses spent, no synthesize). N/A |
| 10 | SSML / punctuation | No SSML controls. FAQ asks people to spell out abbreviations. Live synth not run. N/A |
| 11 | Privacy copy | FAQ/tip/Details disclose the server step. The “Runs on your device” chip does not. P2 |
| 12 | Server-error path | Source catch exists; not live-tested. N/A |
| 13 | Reset | No Reset button; source clears the result when text changes. N/A |
| 14 | Firefox | Create at 0 blocked; no synthesize, no `usage.log`. PASS |
| 15 | Quick Buy | $1 day pass, email only, no card. PASS |
| 16 | Mobile 320/360/390 | Overflow at 320/360; 390 flush. P2 |
| 17 | axe | 0 violations. PASS |
| 18 | Locales | H1/controls English; ar 404; ja source canonical → English. P2 |
| 19 | SEO / blog / YouTube | JSON-LD present, no VideoObject. Blog 200, API-focused, four voices, no $1/$4.99 (9 PARTIAL). No walkthrough (10 FAIL, 12 N/A). FAQ accurate (11 PASS). |
| 20 | Charging | `logUsageNow()` gates Create before synthesize (PASS). |
