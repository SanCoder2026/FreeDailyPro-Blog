Sent: 2026-11-30 04:22 ET

# F2 (P1, code-identical, rerun pending): one trial use per page load
- Download SVG calls the shared `gateAtDownload` in ToolPage-BgjjczZR.js (same bundle as #108–#110, measured live in #108): one charge per tool per page load. Further downloads (new image, other colour count) on the same page are free until reload.
- Could not be measured today (pool at 10/10). Rerun rows D01–D06 in /workspace/deep/RERUN-AFTER-RESET.md.
- Fix: charge per new SVG downloaded.
