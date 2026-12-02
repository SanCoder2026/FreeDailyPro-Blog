Sent: 2026-12-01 20:30 ET

# Pack instructions — FDP-196 Giveaway Winner Picker

Unpack the zip. Every file name in the pack is prefixed with the stamp shown as 2026-12-01-2029-ET- in the report (the staging script replaces it).

Read in this order:

1. `REPORT.md` — what the tool is, official files, charging, fairness, findings, 22-check table, suggested copy.
2. `PRIORITIES.md` — P0–P3 and owner questions.
3. `test-cases.md` — 22 live cases.
4. `findings/` — one file per finding, plus owner questions.
5. `REPRODUCE.md` and `RERUN-AFTER-RESET.md`.
6. `evidence/official/` — official Copy text, draw CSVs, redacted project file.
7. `evidence/ctrlp-at-0.pdf` — Chromium print at 0 remaining.
8. `evidence/js-hashes.txt` and `evidence/js/` if present — shipped picker and RNG.

Official CSV and Copy files are byte-exact captures. The project file in the pack has the pass key redacted; do not treat that field as the live value.
