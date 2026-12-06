Sent: 2026-12-06 12:04 ET

# Test cases — #257 Text Read Aloud

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional Tool, 10/day, $1, $4.99. `usage.check` confirms. PASS |
| 2 | Typo set | N/A — Radix sliders only. Home/End clamp Speed to 0.5–2. |
| 3 | Speak at remain 0 | Cap dialog $4.99 / $1; no speech; no reader; no `usage.log`. Item (c) PASS |
| 4 | False toasts | None at 0. PASS |
| 5 | Print at 0 | Guard quotes $1 (b PASS); Speak, Quick Buy, Share still visible (a P1) |
| 6 | No voices (headless Chromium / Firefox) | Alert shown; Speak disabled. PASS |
| 7 | Play / pause / stop / resume | With a local usage bypass only: Pause/Resume/Stop swap; reader hides on Stop. PASS |
| 8 | Highlighting | Sentence-level (`tts-reader`, current chunk highlighted). Click sentence 2 restarts there. Not word-level. PASS |
| 9 | Long text / Chrome 15 s chunker | `splitIntoChunks(..., 200)` unit tests PASS. Live reader showed 13 chunks including a split run-on. PASS |
| 10 | Non-Latin scripts | `scriptLanguage` maps hi/ar/zh/ja/ko (and ru/ta/bn/te/th). `voiceFor` switches when a matching installed voice exists. Unit tests PASS |
| 11 | Rate / pitch / volume | Sliders 0.5–2 / 0–1; applied on each utterance in source. PASS |
| 12 | File / URL / PDF input | Not offered. N/A |
| 13 | Audio download | None; FAQ/tip honest; points at Text to Speech. PASS |
| 14 | Privacy | No upload; device voices; “Files never stored.” PASS |
| 15 | Reset | No Reset button; clearing the textarea stops speech. N/A / implicit PASS |
| 16 | Firefox | Honest 0-voices path; Speak at 0 with mocked voices is blocked, no `usage.log`. PASS |
| 17 | Quick Buy | $1 day pass, email only, no card. PASS |
| 18 | Mobile 320/360/390 | Overflow at 320/360; 390 flush. P2 |
| 19 | axe | Unnamed sliders ×3, unnamed Voice combobox. P2 |
| 20 | Locales | H1/controls English; ar 404; ja source canonical → English. P2 |
| 21 | SEO / blog / YouTube | JSON-LD present, no VideoObject. Blog 200, names the tool, no prices (9 PARTIAL). No walkthrough (10 FAIL, 12 N/A). FAQ accurate (11 PASS). |
| 22 | Charging | Speak is gated by `logUsageNow` (PASS). Sentence click is not a first-use bypass. |
