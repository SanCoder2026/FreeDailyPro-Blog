Sent: 2026-12-06 10:44 ET

# Test cases — #248 Change Video Frame Rate

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional, 10/day, $1, $4.99. `usage.check` confirms. PASS |
| 2 | Typo set | No number input. Select typeahead only (`4.200`→48). 23.976, 29.97, 1, 120, 0, negatives cannot be entered. N/A as typo-field; P2 completeness |
| 3 | 24→30 at remain 0 | Playable result, repeat note, “Frame rate changed”. 60 frames, 30 fps, 2.000 s video=audio. P1 item (c) |
| 4 | 30→24 | 48 frames, 24 fps, 2.000 s, no repeat note. PASS (preview still P1 at 0) |
| 5 | 30→60 / 48 / 50 | Frames repeated, note shown, duration held. PASS |
| 6 | 60→30, 30→25, 30→12 | Exact target CFR, duration held, smaller file when lowering. PASS |
| 7 | 10 fps → 30 | Repeat note (“was 10 fps”). 60 frames, 2.000 s. PASS |
| 8 | VFR → 30 | Converted to 30 fps CFR, 60 frames, 2.000 s. PASS |
| 9 | 3-frame 30→24 | Duration not preserved: 2 frames / 0.0833 s video vs 0.100 s audio. P2 |
| 10 | Silent 10→24 | `-an`, 48 frames, 2.000 s. PASS |
| 11 | Audio sync (normal clips) | Video duration = audio duration; AAC copied. PASS |
| 12 | Codec / container | Always re-encoded H.264 yuv420p MP4 +faststart. PASS (documented) |
| 13 | Interpolation | Not present (`fps=` only). Honest FAQ. Completeness gap, not a lie |
| 14 | Fake / not-a-video | Text rejected; fake.mp4: “No picture was found…”. PASS |
| 15 | Reset | File cleared; fps stays at last value (60). P2 |
| 16 | Print at 0 | Guard text $1 correct (b OK); buttons still visible (a P1) |
| 17 | Quick Buy | Day Pass $1, email only. PASS |
| 18 | Mobile 320/360/390 | Overflow 9 px / 17 px at 320/360; 390 OK. P2 |
| 19 | axe wcag2a/aa | 1 serious `aria-hidden-focus`. P2 |
| 20 | Locales es/fr/de/pt/hi, ar | Partial; hreflang incomplete; ar 404. P2 |
| 21 | Firefox 30→24 | 41,362 bytes, sha256 identical to Chromium. PASS |
| 22 | SEO / JSON-LD / blog / YouTube | Canonical + 5 JSON-LD, offer $4.99/month; no VideoObject; no blog. PARTIAL / FAIL for YT+blog |
| 23 | Charging / caps | No `usage.log` on Change; Download gated; remain stays 0. Preview leak is P1 (c) |
