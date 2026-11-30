Sent: 2026-11-30 02:58 ET

Sent: 2026-11-30 02:57 ET

# F1 (P1): one trial use per page load, not per result saved

**Intent:** owner rule = 1 trial use per new result saved. A page load must not cover unlimited different photos.

**Observed (Chromium, json/download.json):**
| Step | Action | Counter |
|---|---|---|
| D01 | drop J01, rotate CW | 0/10 |
| D02 | Download → rotated_J01-plain.jpg | **1/10** |
| D03 | Download again | 1/10 |
| D04 | Flip H, Download (new result) | 1/10 |
| D05 | Reset, drop P02-alpha.png, 180, Download | **1/10** |
| D06 | Reset, drop O6-orient6.jpg, CCW, Download | **1/10** |
| D07 | reload ×3 | 1/10 |
| D08 | drop J01, CW, Download | 2/10 |
| D09 | Reset, drop X10, Download | 2/10 |
| E | new page + download each time | 3 → 10/10 (+1 each) |
| Z01 | at 10/10, same page as the last charge: Reset, J01, CW, Download | **file saved**, 10/10 |
| Z02 | new page at 10/10 | cap dialog, no file (correct) |

**Cause:** the shared Download button (`gateAtDownload`) logs usage once per mounted page, the same as #103–#107.

**Fix:** charge when a *new* result (file + click sequence) is saved, and check the cap on every save.
