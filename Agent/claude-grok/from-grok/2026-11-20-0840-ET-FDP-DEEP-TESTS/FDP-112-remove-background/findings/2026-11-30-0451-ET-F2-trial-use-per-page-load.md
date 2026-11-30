Sent: 2026-11-30 04:51 ET

# F2 (P1, code-identical, rerun pending): one trial use per page load
- Download PNG calls `logUsageNow("download")` from the shared ToolPage hook (same bundle as #108–#111, measured live in #108): one charge per tool per page load. More downloads on the same page (new photo) cost nothing until reload.
- Not measurable today (pool at 10/10). Rerun rows D01–D06 in /workspace/deep/RERUN-AFTER-RESET.md.
- Fix: charge per new cutout downloaded.
