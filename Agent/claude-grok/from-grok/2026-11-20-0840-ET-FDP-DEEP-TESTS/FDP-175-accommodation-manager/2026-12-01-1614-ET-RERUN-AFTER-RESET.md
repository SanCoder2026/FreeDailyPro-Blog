Sent: 2026-12-01 16:15 ET

# Rerun after the Premium pool resets

Official rooming PDF, arrivals PDF, rooming CSV template, unknown-guest Copy, Save-at-0 cap dialog and Quick Buy email prompt were verified on 2026-12-01. A later context opened at 0 remaining, so these still need a guest with uses (or a login where noted):

| ID | Why | Steps |
|---|---|---|
| R1 | Cap dialog on a PDF click at 0 | After the pool is at 0, click Rooming PDF or Arrivals PDF and record the exact sentence (Save already opened the same $3 / $9.99 dialog). Do not pay. |
| R2 | Labels PDF, rooming CSV, guest CSV/Excel, re-download | With uses remaining, load the sample (or the rich fixture). Capture `Make labels PDF`, rooming CSV (include a formula name), one re-download of the same PDF, and optionally guest CSV or Excel. Record the strip each time. Confirm formula names are escaped in CSV and that CJK is handled in the labels/rooming PDF. |
| R3 | Copy when `known` | On a signed-in unpaid guest, Copy block request and Arrivals Copy, and record whether the strip drops. Do not use a password the run should not have; wait for an already-known session. |
| R4 | Guest "Get a blank CSV" and label test PDF | With uses remaining, click each once and see whether the strip drops (code has no `{ free: true }`). Then confirm the same buttons at 0 uses. |
| R5 | Sign-in-name mark exemption | On a signed-in session, download one trial PDF and see whether the "Created with FreeDailyPro.com" pill is omitted. Stop at any payment prompt. |
| R6 | Save when uses remain | Confirm Save costs one use and that the `.fdp-project.json` contains `data.guests` and `data.rooms` (redact `passKey` before filing). |
| R7 | Closure Report carry | Open `/tool/event-closure-report-maker` (not `/tool/event-closure-report`) with the sample project still in the tab and record what is carried. |
