Sent: 2026-11-30 05:43 ET

# F2 (P1, verified live): the Premium pool answers inconsistently and lets fresh profiles through
- After the network's Premium pool was spent (2/2), new guest profiles (new `fdp-device-id`) got either `usage.check` → `{"allowed":false,"usageToday":2}` (blocked, cap dialog) or `{"allowed":true,"usageToday":0}` (Generate works, real download).
- Pool probe, live/pool.json (05:07–05:10 ET, Chromium/WebKit/Firefox in turn, 15 s apart): #0 blocked, **#1 collage**, #2 blocked, #3 blocked, **#4 collage** (the page loaded with "0 remaining today", but the check at Generate said allowed:true/0), **#5 collage**.
- Other fresh profiles that made real collages + downloads after the pool was spent: Z1, Z2, Z3 (zero-z*.json), Z05 (broken.json), D06, the WebKit, Firefox, iPhone 13 and Pixel 7 runs. Blocked attempts are logged in live/blocked-attempts.jsonl.
- Together with F1, a private window + one open tab = unlimited Premium.
- The Professional pool, in contrast, showed "0 remaining" in every fresh profile in #108–#112.
- Owner Q3: per device, network or account?
