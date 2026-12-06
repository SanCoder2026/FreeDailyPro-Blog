Sent: 2026-12-06 10:38 ET

# Test cases — #247 Add Audio to Video

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional, 10/day, $1, $4.99. `usage.check` confirms. PASS |
| 2 | Typo set on fade and delay | `4.200` invalid step; `1e9`→`09`; `10-20`→`020`; `49,99`→`4999`; `-1`→`0`; `7.5` ok. Volume N/A (range). FAIL (P2) |
| 3 | Default mix at remain 0 | Full playable result + “Sound added”. P1 item (c) |
| 4 | Replace at remain 0 | Playable result, note “The original sound was replaced.” Picture stream-copied. P1 (c) |
| 5 | Short audio, no loop | Notice shown; mix keeps original under the gap (notice over-states “silent”). P2 copy |
| 6 | Short audio, loop | 2.000 s filled; no trailing silence; higher mean level than no-loop. PASS |
| 7 | Long 5 s audio | Cut to 2.000 s video length. PASS |
| 8 | Fade 0.5, delay 0.5, volume 50%, Replace | Leading ~0.62 s silence, quieter program (−34.4 dB mean). PASS |
| 9 | Silent video | Output has new audio; post-run note correct; pre-run UI wrong (`videoHasAudio=null`). P2 |
| 10 | OGG / AAC 32 kHz / MP3 22 kHz / WAV 48 kHz | All succeed; audio resampled to AAC 44.1 kHz stereo. PASS |
| 11 | Mono source | Accepted, written as stereo. PASS |
| 12 | Fake MP3 / WAV | Unreadable alert, Make disabled. PASS |
| 13 | not-a-video.txt | Toast, not accepted. PASS |
| 14 | fake.mp4 | Accepted, then generic F12 codec toast. P3 |
| 15 | Reset | Clears files and options, returns drop zone. PASS |
| 16 | Print at 0 | Guard text $1 correct (b OK); buttons still visible (a P1) |
| 17 | Quick Buy | Day Pass $1, email only, no card submitted. PASS |
| 18 | Mobile 320/360/390 | Overflow 9 px / 17 px at 320/360; 390 OK. P2 |
| 19 | axe wcag2a/aa | 0 violations. PASS |
| 20 | Locales es/fr/de/pt/hi, ar | Partial translations; hreflang incomplete; ar 404. P2 |
| 21 | Firefox replace | 51,645 bytes, sha256 identical to Chromium. PASS |
| 22 | SEO / JSON-LD / blog / YouTube | Canonical + 5 JSON-LD blocks, offer $4.99/month; no VideoObject; no blog. PARTIAL / FAIL for YT+blog |
| 23 | Charging / caps | No `usage.log` on Make; Download gated; remain stays 0. Caps copy correct. Preview leak is P1 (c) |
