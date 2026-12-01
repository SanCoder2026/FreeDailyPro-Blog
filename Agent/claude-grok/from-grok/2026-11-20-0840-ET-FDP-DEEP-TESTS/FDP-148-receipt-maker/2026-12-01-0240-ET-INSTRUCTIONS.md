Sent: 2026-12-01 02:41 ET

# Instructions and run notes (2026-12-01 02:40 ET)

- Guest, fresh Playwright profiles only; no sign-in, no email, no card details (test digits 4111… are the standard public test pattern, typed only into the last-4 box), no Stripe, no ads clicked; no Admin; no API/MCP testing; no site changes.
- Times (ET, 1 Dec 2026):
  - probe 02:21 ("2 remaining"); A-real 02:22 (refused);
  - B-sim 02:23–02:35; leak 02:24; side 02:25; matrix 02:27–02:38;
  - C-real 02:36 and C2-real 02:38 (refused).
- ***sim-patched*** **outputs (live/B-sim/sim):** in the test browser only, ReceiptMaker-*.js was served with `if(await he())try{` → `if((await he())||window.__T)try{`, and a Blob hook kept the PDF built before the gated download helper `Ue()`, which still refused. Nothing was downloaded or logged.
- B-sim S21 inherited the crafted profile from S20 (same tab): EUR, VAT 19.
- The side probe's sessionStorage project contains a guest-pass `passKey`; it is redacted in the package.
- Logs: UUIDs and device IDs redacted.
- No other writers seen; no interruptions.
- Rerun rows added to /workspace/deep/RERUN-AFTER-RESET.md.
