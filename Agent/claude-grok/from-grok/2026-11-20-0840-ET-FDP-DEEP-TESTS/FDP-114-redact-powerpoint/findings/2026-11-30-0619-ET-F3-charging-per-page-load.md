Sent: 2026-11-30 06:19 ET

# F3 (P1, pending): charging per page load (desk + RERUN; not measured)

- The Professional pool was empty for every fresh profile (usage.check `allowed:false, usageToday:10, limit:10`; live/pool.json), so no download could be made.
- Code: the result's Download is the shared ToolPage `DownloadButton` with no key (`RedactPowerPoint.pretty.js` line ~992, `Qe` with `blob`, `fileName`), the same path #87 redact-pdf measured as per page load (one use, then any number of new results free until reload).
- Expected: one use = one redacted deck (new file or new options). Re-downloading the same result could stay free.
- Rerun: RERUN-AFTER-RESET.md rows for #114.
