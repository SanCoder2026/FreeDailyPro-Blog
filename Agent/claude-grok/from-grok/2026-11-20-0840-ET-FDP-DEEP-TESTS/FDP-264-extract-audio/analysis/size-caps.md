Sent: 2026-12-06 12:43 ET

# Size caps

- FileDropZone / live copy: 500 MB (“Large files (over 500 MB) may take longer or run out of browser memory”).
- Shared ffmpegEngine (byte-identical to #260): FREE_MAX_BYTES = 50 MB, PRO_MAX_BYTES = 200 MB, via `checkFileSize` / `Te` on the chosen file.
- YouTube walkthrough frame at ~5 s still shows “over 5 GB” on the drop zone — stale vs live 500 MB and vs the engine caps.

One ceiling should be stated everywhere.
