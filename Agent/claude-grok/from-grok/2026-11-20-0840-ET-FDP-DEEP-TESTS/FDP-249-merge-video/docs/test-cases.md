Sent: 2026-12-06 10:51 ET

# Test cases — #249 Merge Videos

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional, 10/day, $1, $4.99. `usage.check` confirms. PASS |
| 2 | Typo set | N/A (no number input) |
| 3 | Merge at remain 0 | Cap dialog, no result player, no `usage.log`. Item (c) PASS |
| 4 | Print at 0 | Guard text $1 correct (b OK); Drive / Merge / Clear / Share still visible (a P1) |
| 5 | 2 clips | List, sizes, times, “Total length about 0:04”. PASS |
| 6 | 3 clips + remove | Third adds and removes cleanly. PASS |
| 7 | Reorder arrows | Swap works. PASS |
| 8 | Drag reorder | Not offered (FAQ: arrows only). N/A |
| 9 | Duplicate file | Toast, not added. PASS |
| 10 | Mixed res / shape notes | first / landscape / portrait / square notes are accurate. PASS (encode not live-run) |
| 11 | MP4 + WebM + MOV in the list | All three appear. PASS (encode blocked at 0) |
| 12 | Silent + voiced queued | Both listed; source would `anullsrc`. Encode not live-run |
| 13 | Fade 0.5 s | Checkbox and overlap qualifier work; clock rounding / short-clip math is P2 |
| 14 | 20 unique short clips | All accepted, no cap message. P2 |
| 15 | very short + fade total | Shows 0:00 with fade still subtracted. P2 |
| 16 | Fake / not-a-video | Text rejected; fake.mp4 listed (merge then capped). PASS / encode not run |
| 17 | Clear | Files go; shape / Fill / Fade stick. P2 |
| 18 | Quick Buy | Day Pass $1, email only. PASS |
| 19 | Mobile 320/360/390 | Overflow at 320/360; tap reorder works; icons 44×44. P2 layout |
| 20 | axe | 1 serious `aria-hidden-focus` on `aside`. P2 |
| 21 | Locales | H1 translated; blurb English; hreflang incomplete. P2 |
| 22 | Firefox | Same cap dialog, no output. Byte parity of a merge is N/A (both blocked) |
| 23 | SEO / blog / YouTube | Canonical + 6 JSON-LD including VideoObject; blog exists and cites 10 trial usages; walkthrough stale / “free” wording. 12 FAIL |
| 24 | Charging | Drops do not log; Merge checks allowed and stops. PASS |
