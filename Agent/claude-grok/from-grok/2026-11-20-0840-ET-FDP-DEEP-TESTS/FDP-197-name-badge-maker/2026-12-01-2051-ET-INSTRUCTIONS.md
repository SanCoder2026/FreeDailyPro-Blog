Sent: 2026-12-01 20:51 ET

# Pack instructions — FDP-197 Name Badge Maker

Unpack the zip. File names are prefixed with the stamp shown as 2026-12-01-2051-ET- in the report (the staging script replaces it).

Read in this order:

1. `REPORT.md` — what the tool is, pool and freeze note, same-engine PDF measurements, findings, 22-check table, suggested copy.
2. `PRIORITIES.md` — P0–P3 and owner questions.
3. `test-cases.md` and `RERUN-AFTER-RESET.md` — official downloads on this URL were not captured after the page froze; rerun first.
4. `findings/` — one file per finding.
5. `evidence/probe-*` — live screenshots from the 20:31 EST probe that still responded.
6. `evidence/same-engine-177-name-badges-5392.pdf` — official 5392 PDF captured earlier today from the **identical** `NameBadgeMaker` / `badgePdf` / `labelPdf` hashes inside Guest Manager #177. It is a same-engine reference, not a #197-metered download.
7. `evidence/js-hashes.txt` and the shipped picker modules.

Do not treat the #177 PDF as proof of charging on `/tool/name-badge-maker`.
