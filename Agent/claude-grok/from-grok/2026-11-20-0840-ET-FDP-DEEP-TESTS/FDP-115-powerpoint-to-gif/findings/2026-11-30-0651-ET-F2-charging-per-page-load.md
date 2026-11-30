Sent: 2026-11-30 06:51 ET

# F2 (P1, pending): charging per page load (desk + RERUN; not measured)

- Download is the shared ToolPage `DownloadButton` (`Ue` in PowerPointToMedia, `blob`, `fileName`, no key). ToolPage-BgjjczZR.js has the same md5 as #114, where the same button was read as one use per page load (and #87 measured it).
- Expected: one use = one GIF (new file or changed settings). Re-downloading the same GIF can stay free.
- Rerun: RERUN-AFTER-RESET.md rows for #115.
