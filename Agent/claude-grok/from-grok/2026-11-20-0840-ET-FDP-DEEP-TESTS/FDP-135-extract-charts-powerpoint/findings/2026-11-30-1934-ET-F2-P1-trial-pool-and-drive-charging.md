Sent: 2026-11-30 19:35 ET

# F2 (P1): Professional trial pool answers inconsistently; Drive is charged before sign-in

**Intent:** a new visitor gets 10 trial uses of Professional Tools a day and pays when they run out.
**Why it matters:** if a first-time visitor is told "You've used today's 10 trial uses" after one download, they don't feel "wow"; they feel cheated. That costs sign-ups and trust. It is the same anomaly as #132 F4 / #133 F9 / #134 F2 (Premium), now confirmed on the Professional pool.

**Evidence (live/P*-*/pool-log.json, live/S-*/pool-log.json; usage answers verbatim, deviceId redacted). Times are after the 7 PM ET reset.**
- **Normal case:** L00–L09 (9 fresh Chromium profiles, 19:14–19:20 ET) and P1-chromium: 1 use per new output, and re-downloading an identical output (same bytes) is free. 12 downloads with format switches and re-drops used 6 uses (10 → 4).
- **P2-firefox (fresh profile):** usage.log after the 1st download → usage.check answers `allowed:false, usageToday:10`. The strip drops 10 → **0**, and the 2nd download shows the cap dialog "You've used today's 10 trial uses".
- **P3-webkit (fresh):** 10 → 9 → **0** (answer usageToday:10) → cap dialog on the 3rd. Then Save to Google Drive: the next answer is `allowed:true, usageToday:2`, so it opens Google sign-in and **charges** (usage.log, strip **7**).
- **S-* (9 fresh profiles, 3 per engine, 19:25 ET):** all were refused at the 1st, 2nd or 3rd download. S-webkit-3 was refused on its **first** download (answer usageToday:10 before any use). S-webkit-2 flipped NO10 → ok1 → NO10.
- **After that, every fresh profile on this network starts at "0 remaining today"** (side run, 19:27 ET).
- **P4-drivefirst (fresh):** Save to Google Drive before any download → Google sign-in popup (closed, no sign-in) → **usage.log, 10 → 9**, with no file saved anywhere.

**Reading:** the answers look like a network-wide (IP) count mixed with the device count. If an IP cap is intended, the wording is wrong and it hits offices/schools behind one IP (Q2). If not, it is a counting bug.

**Fix (outcome):** one source of truth per visitor. A fresh profile always sees what it really has left. If there is an IP limit, the dialog says so ("Many trial uses came from your network today…") and never claims "You've used 10". Charge Drive only after the file is saved. Gate Drive exactly like Download.

**Retest:** px135-pool.js on 3 engines + 9 S-profiles from a fresh network after 7 PM ET: every profile gets 10, 1 per new output, Drive gated like Download and charged after the save.
