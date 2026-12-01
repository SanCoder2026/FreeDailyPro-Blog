Sent: 2026-12-01 11:05 ET

# Rerun after the Premium pool resets · 2026-12-01 11:04 ET

Why: no fresh guest with Premium trial uses appeared from 10:03 to 11:03:31 ET (64 fresh-guest checks, every one "0 remaining today"), so no real Word or PDF was saved. Check 16 is UNVERIFIED-GATED. No P0/P1 depends on these rows: F1 (P1) is confirmed on the real page's Preview, which uses the same builder as the files.

Script: `scripts/px160-charge.js` (`TRIES=90 node scripts/px160-charge.js`). It waits for a guest with uses, fills the standard inputs (`fill160.js`), then runs Word, PDF, PDF, Word, PDF on the same page, logging usage calls, toasts, dialogs and files.

| # | step | expected (from code) | check |
|---|---|---|---|
| R1 | strip on load | "2 remaining today" (Premium pool) | strip text |
| R2 | Word (use 1) | one usage.log; strip 1; `proposal-zelda-harbor-gmbh.docx` saved; no mark | newLogs = 1; open file |
| R3 | PDF (use 2) | one usage.log; strip 0; PDF saved with the “Created with FreeDailyPro.com” mark | newLogs = 1; ana160.py on the file; mark position vs body text (no footer exists) |
| R4 | PDF again, same inputs, at 0 | same file hash, so the keyed gate returns "free": saved without a new log, or the cap dialog | newLogs = 0; file or dialog |
| R5 | Word again at 0 | same as R4 for the Word key | newLogs = 0 |
| R6 | edit one price, PDF at 0 | new key: cap dialog, no file | dialog text |
| R7 | Ctrl+P after 0 | web page print only, preview cut off (as at 10:2x) | ctrlp-after.pdf |
| R8 | totals in the real files | same text as sim: Total $5,450.49 (F1) | ana160.py |
| R9 | other Premium tool after R3 | 0 left (shared pool) | strip text |
