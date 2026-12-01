Sent: 2026-12-01 01:17 ET

# Instructions and run notes (2026-12-01 01:16 ET)

- Guest, fresh Playwright profiles only; no sign-in, no email, no card, no Stripe, no ads clicked; no Admin; no API/MCP testing; no site changes.
- Times are box time (ET), 1 Dec 2026:
  - probe 00:44; A-real 00:47; B-sim 00:48–00:55; leak 00:56; C-real-S3/S9/S10/S12 00:57–01:02;
  - side ~01:02 (strip showed "2 remaining"); profile 01:04; matrix 01:05–01:13.
- ***sim-module*** **outputs (B-sim/sim):** in the test browser only, the harness imports the page's own modules (`/assets/numberInput…`, `/assets/docBuilders…`, `/assets/legalDocUtils…`).
  - It normalises the values as the page does, builds the stub with `docBuilders.e`, and makes the PDF with `legalDocUtils.a(…, {noDownload:true})`.
  - The Word file is the Blob that `legalDocUtils.g` creates before its gated download step. B-sim was refused, so the site's own download step did nothing and no use was logged.
  - Check: R1 sim Word = real Word except `docProps/core.xml` timestamps; R1 sim PDF text = real PDF text minus the trial badge line.
- The leak probe made one real PDF download (allowed at 00:56). It was not saved; it was used only to watch the network.
- Logs: UUIDs and device IDs redacted. The crafted profile carries a tiny generated red PNG.
- No other writers were seen in the scratch folder, and there were no interruptions.
- Rerun rows were added to /workspace/deep/RERUN-AFTER-RESET.md.
