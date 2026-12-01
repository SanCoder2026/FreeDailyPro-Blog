Sent: 2026-12-01 01:43 ET

# Instructions and run notes (2026-12-01 01:42 ET)

- Guest, fresh Playwright profiles only; no sign-in, no email, no card, no Stripe, no ads clicked; no Admin; no API/MCP testing; no site changes.
- Times are box time (ET), 1 Dec 2026:
  - probe 01:17; A-real 01:19; B-sim 01:21–01:37; leak 01:23; side 01:27; matrix 01:28–01:36;
  - C-real 01:29; D-sim 01:31; msg 01:35; zero 01:39.
- ***sim-patched*** **outputs (live/B-sim/sim, live/D-sim/sim):** in the test browser only, a route handler served TradeDocumentTool-*.js with `if(await Le())try{` replaced by `if((await Le())||window.__T)try{`.
  - An init script wrapped `window.Blob` to keep PDF Blobs. The PDF is built by the page's own `ut()` before the page's own gated download step `Me()`, which still refused, so no file was downloaded and no use was logged.
  - Expected difference from a real file: the "Created with FreeDailyPro.com" line the download step adds for trial users (not verified live; rerun row).
  - In patched runs the success toast after the refused download is an artifact of the patch, not a finding.
- The pool's two allowed uses at 01:27 were spent by the side probe's Save profile and Save project clicks. That was not planned, and it is how F1 was found. No real PO PDF could be made afterwards.
- D-sim S21 inherited the crafted profile from S20 (same tab session): EUR, VAT 19%, A4. Expected values account for it.
- Logs: UUIDs, device IDs and the sample project's guest-pass `passKey` redacted. testfiles/profile-crafted.json carries a tiny generated PNG; logo-ZQXLOGO.png is a generated image (there was no image input on the page to use it).
- No other writers were seen in the scratch folder, and there were no interruptions.
- Rerun rows were added to /workspace/deep/RERUN-AFTER-RESET.md.
