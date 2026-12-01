Sent: 2026-12-01 04:27 ET

# Rerun after the pool resets (FDP-151) 2026-12-01 04:26 ET

| what | why | how |
|---|---|---|
| Double charge, again (PDF alone, then CSV alone on another fresh guest) | F2 was seen on one real run (04:09); a second sighting rules out pool flicker | `node scripts/px151-charge.js` (stops after the first guest with uses) |
| Real CSV, Excel and ZIP | refused after the PDF took both uses; the sim files show the content, and the real ones would confirm a clean download and no mark | edit the order in `px151-charge.js` (csv first) |
| Save project with uses left | is it charged, and how many? (locked at 0) | `px151-charge.js` with saveProject first |
| Real PDF for SPEC and S2000 | sim only; check the mark line on every page of a 53-page PDF and non-Latin text | `px151-live.js` without the patch while uses remain |
