Sent: 2026-12-01 08:52 ET

# Rerun after the pool resets (FDP-158) 2026-12-01 08:51 ET

The Premium pool flickered to 2 at 07:45:49, 08:16:47 and 08:47:10 ET; PDF, PDF again, Word, Back up and the gate at 0 on the same page were all captured on the real page. No P0/P1 row is pending: F2 (Word) is confirmed by the site's own builder in a live browser and by two real clicks; F1 is confirmed on the page and in the site-built PDF.

| # | row | why |
|---|---|---|
| R1 | After the Word fix: Download Word with uses left, then Word again at 0 on the same page | at 08:17:23 Word at 0 skipped the cap dialog and went straight to the (failing) build; confirm the gate holds for Word once it makes files, and that Word files carry or skip the mark as the owner decides (Q3) |
| R2 | After the Word fix: open the .docx in Word and LibreOffice | fidelity, tables, non-Latin text, page breaks (the file has never been produced) |
| R3 | Download PDF on Safari/WebKit and Firefox with uses left | per-browser save path |
| R4 | Restore odd backup files live (non-JSON, other tool, >5 MB) | messages checked from code only |
