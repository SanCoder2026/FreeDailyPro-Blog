Sent: 2026-12-01 17:25 ET

# F3 — Official files, mark and Ctrl+P (P2)

Official programme PDF, cue-sheet PDF, schedule Excel/CSV, checklist Excel/CSV and catering CSV were not captured: the Premium pool stayed at 0 (UNVERIFIED-GATED). The step modules are hash-identical to #166, #162, #172 and #164, so the known layout issues travel with them: empty PDF `/Title` on the pdf-lib outputs, and on the cue sheet the trial mark can cover the page number (#172 F3). Non-Latin text as images or dropped in the official PDFs was not re-tested on a real file here; accented `Présentateur` was stored in the project after import.

Ctrl+P of the schedule at 0 remaining (17:21 ET America/New_York): `ctrlp-schedule.pdf`, 392,419 bytes, 3 Letter pages, Chromium/Skia, title "Event Program & Show-Day Planner - Schedule, Cue Sheet." The file includes the trial strip, Quick Buy, form chrome and the Friday preview with the correct times. It does **not** carry the "Created with FreeDailyPro.com" pill. That is a print bypass of the trial mark and of the download gate.

CSV formula injection: the shared exporter (`csv-DBvSFDe9.js`, used by useProject, identical to #166) prepends `'` to cells starting with `= + - @` and writes a UTF-8 BOM. A formula-looking import (`=CMD|calc`, presenter `+123`, notes `@SUM(A1)`) was stored in the project. Whether an official CSV would escape those cells is UNVERIFIED until a real file is captured; the code path says it should.

No Word button on any step (the #158 `nodebuffer` error is N/A here). No ICS button.
