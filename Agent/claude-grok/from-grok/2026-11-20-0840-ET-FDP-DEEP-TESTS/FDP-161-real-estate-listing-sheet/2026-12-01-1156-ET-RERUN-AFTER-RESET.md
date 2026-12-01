Sent: 2026-12-01 11:57 ET

# Rerun after the Premium pool resets · 2026-12-01 11:56 ET

Why: no fresh guest with Premium trial uses appeared from 11:23:46 to 11:56:06 ET (35 checks, every one "0 remaining today"), so no real flyer was saved. Check 16 is UNVERIFIED-GATED. F1 and F2 (P1) do not depend on these rows. They come from the site's own unchanged builder (sim), and F1 also shows on the real page (price hint and on-page payment).

Script: `TRIES=60 node scripts/px161-charge.js`. It waits for a guest with uses, adds 5 photos (GPS JPEG first), fills the standard inputs (`fill161.js`), then:
- Download (use 1);
- the same Download again;
- edit the price and Download (use 2);
- edit again and Download at 0.

| # | step | expected (from code) | check |
|---|---|---|---|
| R1 | strip on load | "2 remaining today" (Premium pool) | strip text |
| R2 | Download (use 1) | one usage.log; strip 1; `42-zelda-harbor-lane-flyer.pdf`; "Flyer downloaded" | newLogs = 1 |
| R3 | mark on the real PDF | “Created with FreeDailyPro.com” badge bottom right (x 449–598, y 14–34 pt) | `ana161.py`: text under the badge (website on the contact line) |
| R4 | same Download again, same inputs | same file key, so no new use, or the cap after use 2 | newLogs = 0 |
| R5 | edit price, Download (use 2) | one usage.log; strip 0 | newLogs = 1 |
| R6 | the real PDF from R2 | no open house box and no payment line (F2), same text as `live/sim/us-default.pdf` | `ana161.py` text |
| R7 | GPS in the real PDF | no Exif or GPS bytes (photos re-encoded) | `rawMarkers` |
| R8 | edit again, Download at 0 | cap dialog; no file | dialog text |
| R9 | Ctrl+P after 0 | the web form only | ctrlp-after.pdf |
| R10 | another Premium tool after R5 | 0 left (shared pool) | strip text |
