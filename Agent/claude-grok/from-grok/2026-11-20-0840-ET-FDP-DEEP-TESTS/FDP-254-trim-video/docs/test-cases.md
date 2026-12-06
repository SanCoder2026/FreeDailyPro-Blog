Sent: 2026-12-06 11:35 ET

# Test cases — #254 Trim & Cut

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional, 10/day, $1, $4.99. `usage.check` confirms. PASS |
| 2 | Typo set | `10-20` / `49,99` rejected; `-1` rejected; `4.200` / `7.5` accepted as seconds; `1e9` parsed as a number (blocked here as start > end). PARTIAL |
| 3 | mm:ss / hh:mm:ss | `0:01.5` and `0:00:02` accepted, Trim enabled. PASS |
| 4 | start > end / zero-length / start at or past duration | Clear messages, Trim disabled. PASS |
| 5 | End beyond duration | End `10` on an 8.0 s clip: no alert, Trim enabled. P2 |
| 6 | Trim Exact at remain 0 | Playable 2.000 s result + “1 segment(s) trimmed!” toast; remain stays 0. Item (c) P1 |
| 7 | Download at 0 | Cap dialog, no file, no `usage.log`. Download gate PASS; does not cancel P1-1 |
| 8 | Print at 0 | Guard text $1 correct (b OK); many action buttons still visible (a P1) |
| 9 | Exact keyframe accuracy | First frame green (= source at 1.5); 2.000 s, 60 frames; audio 440 Hz then 880 Hz. PASS |
| 10 | Fast stream-copy / early start | Starts at keyframe 0 (red, 220 Hz), ~3.57 s, toast ~1.7 s early. PASS |
| 11 | A/V sync (CFR Exact) | First/last colours and tones match the requested window. PASS |
| 12 | Two segments + merge | 0–1 and 2–3 Exact, then merge: 2.000 s, red then 660 Hz. Merge download at 0 is capped. PASS |
| 13 | Keyboard handles | Frame ArrowRight is a no-op (round to 0.1). Shift+ArrowRight moves 1 s. P2 |
| 14 | Short 3-frame | 0–0.1 stays 3 frames / 0.100 s. PASS |
| 15 | VFR | Video 0.500 s vs audio 1.500 s on a 0.5–2.0 Exact cut. P2 |
| 16 | WebM / MOV / silent | Exact MP4 1.000 s (WebM, MOV); silent 1.600 s, no audio. PASS |
| 17 | Fake / not-a-video | Text rejected; fake.mp4 unreadable, trial not used, Trim disabled. PASS |
| 18 | New | File and time fields cleared. PASS |
| 19 | Quick Buy | Day Pass $1, email only. PASS |
| 20 | Mobile 320/360/390 | Overflow at 320/360; 390 flush; handles 12×32. P2 |
| 21 | axe | 0 violations. PASS |
| 22 | Locales | H1 translated on es/fr/de/pt/hi; blurb/drop English; ar 404; ja canonical → English. P2 |
| 23 | Firefox byte parity | Exact 1.5–3.5 identical to Chromium (35,999 bytes). PASS |
| 24 | SEO / blog / YouTube | Blog accurate on modes and 10/50/200 but omits $1 / $4.99; FAQ Q1 stale; walkthrough uses “free” in the title and description. 9 PARTIAL · 11 FAIL · 12 FAIL |
| 25 | Charging | Drops do not log (gateAtDownload). Trim and merge are not gated (P1). Download is gated and does not log at 0. |
