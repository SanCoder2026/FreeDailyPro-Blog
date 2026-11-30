Sent: 2026-11-30 03:33 ET

# F1 (P1, code-identical, live rerun pending): one trial use per page load
- The tool uses the shared Download button with `gateAtDownload` (ImageFilters-UoShX3SF.js → ToolPage-BgjjczZR.js, the **same hash** measured live in #108).
- #108 measured live (2026-11-30 ~02:27 ET):
  - the first Download → 1/10;
  - 4 more downloads on the same page, including Reset + new files → still 1/10;
  - after reloads, the next Download → 2/10;
  - at 10/10, the page that had just charged still downloaded a new result.
- **Today (#109):** the Professional pool was already at 10/10 for the network, so this was not re-measured. Real behaviour at 0 is confirmed: the cap dialog appears and no file is saved (ZZ1, ZZ2, PV-J01, and the first case on every corpus page).
- **Rerun:** px109-live.js `download` after the midnight UTC reset (row #109 in RERUN-AFTER-RESET.md). Expected per the owner rule: each new result saved = 1 use.
