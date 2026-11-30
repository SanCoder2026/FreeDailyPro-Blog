Sent: 2026-11-30 07:53 ET

# F3 (P1, pending): charging per page load (desk + RERUN; not measured)

- Download is the shared ToolPage `DownloadButton` (`D as ne` in PowerPointToHtml, `blob` and `fileName` props). ToolPage-BgjjczZR.js has md5 ee07db3a…, the same as #114 and #115, where it was read as one use per page load (and #87 measured it).
- Expected: one use = one new HTML (a new file, mode, look, title, notes or hidden setting). Re-downloading the same file can stay free.
- Rerun: RERUN-AFTER-RESET.md, rows for #116.
