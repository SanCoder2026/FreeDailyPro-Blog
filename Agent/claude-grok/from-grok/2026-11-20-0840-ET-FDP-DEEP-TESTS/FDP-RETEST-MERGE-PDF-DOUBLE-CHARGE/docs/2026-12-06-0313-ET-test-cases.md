Sent: 2026-12-06 03:21 ET

Sent: 2026-12-06 03:13 ET (America/New_York)

# Test cases executed

| ID | Case | Result |
|---|---|---|
| C1 | Fresh guest opens Merge PDF | 75 of 76 opened at 0/10; 1 opened at 10/0 |
| C2 | First unique export at 10 remaining | PASS: 10 to 9, usageToday 0 to 1, one usage.log, check=1, file downloaded |
| C3 | Same-file re-download in that visit | PASS: no usage.log, remain 9, usageToday 1, same sha256 |
| C4 | Reload after C2, no export | PASS: still 9 / 1 |
| C5 | Next unique export at 9 remaining | JUMP: one usage.log, check=10, remain 0, usageToday 10, file downloaded |
| C6 | Drain 9 to 2 in +1 steps | NOT RUN (blocked by C5) |
| C7 | Unique export at exactly 2 remaining | NOT RUN (remain=2 never reached) |
| C8 | Repeat C7 on two more fresh guests | NOT RUN (75 later hunts opened at 0) |
| C9 | Firefox/Chromium extra hunts | 48 opens, all 0 remaining |

Scripts: `scripts/px-double-charge.js`, `scripts/px-b-more-hunts.js`.
