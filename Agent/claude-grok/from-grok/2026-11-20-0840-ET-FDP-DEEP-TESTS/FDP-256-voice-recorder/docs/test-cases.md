Sent: 2026-12-06 11:52 ET

# Test cases — #256 Voice Recorder

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Premium Application, 2/day, $3, $9.99. `usage.check` confirms. Not a Workflow plan; not GATED. PASS |
| 2 | Typo set | N/A — no numeric fields |
| 3 | Record at remain 0 | Playable WebM/Opus result; remain stays 0. Item (c) P1 |
| 4 | Download at 0 | Cap dialog $9.99 / $3, no file, no `usage.log`. Download gate PASS; does not cancel P1-1 |
| 5 | Download as MP3 at 0 | Same cap, no file, no `usage.log`. PASS (gate) |
| 6 | Print at 0 | Guard quotes $1 (b P1); action buttons leak (a P1) |
| 7 | Pitch / format | Chromium 3.00 s, Opus, 48 kHz, mono, 440 Hz. PASS |
| 8 | Pause / resume | Timer shows “(paused)” and stops; file 5.1 s continuous 440 Hz, not wall 6.5 s. PASS |
| 9 | Level meter | Bar width 3.125% on the fake tone; quiet warning did not fire. PASS |
| 10 | Max duration | None in UI or source. P2 |
| 11 | Trim / noise | Not offered in-tool; links to Audio Trimmer / Converter. N/A (split is intentional) |
| 12 | Denied / no device | Specific alerts + sibling links. PASS |
| 13 | Reload mid-recording | Take discarded; Start Recording returns. PASS |
| 14 | Record Again | Clears the result. PASS |
| 15 | Privacy | Local / in-tab only; FAQ and About match. PASS |
| 16 | Firefox | Playable WebM/Opus at 0 (2.81 s, ≈1000 Hz fake tone). Not byte-identical (expected). PASS |
| 17 | Quick Buy | Premium Day Pass $3, email only, no card. PASS |
| 18 | Mobile 320/360/390 | Overflow at 320/360; 390 flush. P2 |
| 19 | axe | 0 violations. PASS |
| 20 | Locales | H1 translated; blurb/controls English; ar 404; ja source canonical → English. P2 |
| 21 | SEO / blog / YouTube | JSON-LD present. Blog 200 but “Free Tools” / no $3 (9 PARTIAL). Walkthrough stale: 10 free uses, no Premium prices (12 FAIL). FAQ accurate (11 PASS). |
| 22 | Charging | Start/Stop are not gated (P1). Download and MP3 are gated and do not log at 0. |
