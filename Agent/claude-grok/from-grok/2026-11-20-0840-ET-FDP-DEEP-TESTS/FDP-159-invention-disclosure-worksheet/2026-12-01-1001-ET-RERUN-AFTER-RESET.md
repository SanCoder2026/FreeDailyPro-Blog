Sent: 2026-12-01 10:02 ET

# Rerun after the pool resets (FDP-159) 2026-12-01 10:01 ET

No guest with Premium uses left appeared in 70 fresh guests from 08:54 to 09:59 ET. No P0/P1 depends on these rows: the privacy check (0 marker hits, no network or storage calls in the tool), the gate at 0 (cap dialog, no print) and the Ctrl+P bypass were all verified. Script: `scripts/px159-charge.js` (already written; it runs these steps in order when a guest shows uses left).

| # | row | why |
|---|---|---|
| R1 | With 2 uses: press Print / Save as PDF; count usage.log | confirm one use per press or per page load; no double count |
| R2 | Press again on the same page; edit a field and press again | code predicts no further use on the same page load |
| R3 | Reload, refill, press | code predicts one more use |
| R4 | Save the printed sheet from a real Chrome "Save as PDF" (headers on and off) | compare with the dom print renders; check the browser's default header/footer state |
