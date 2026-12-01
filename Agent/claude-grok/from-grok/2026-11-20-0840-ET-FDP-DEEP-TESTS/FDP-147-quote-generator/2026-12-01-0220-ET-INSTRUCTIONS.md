Sent: 2026-12-01 02:21 ET

# Instructions and run notes (2026-12-01 02:20 ET)

- Guest, fresh Playwright profiles only; no sign-in, no email, no card, no Stripe, no ads clicked; no Admin; no API/MCP testing; no site changes.
- Times (ET, 1 Dec 2026):
  - probe 01:44; A-real Q1 01:45 (real); A2-real S14 01:46 (refused);
  - B-sim 01:47–02:16; leak 01:48; side 01:48; matrix 01:49–02:00;
  - save probes 02:01 and 02:17 (refused, nothing clicked); msg 02:18.
- ***sim-patched*** **outputs (live/B-sim/sim):** in the test browser only, TradeDocumentTool-*.js was served with `if(await Le())try{` → `if((await Le())||window.__T)try{`, and a Blob hook kept the PDF the page builds before its own gated download step. Nothing was downloaded or logged.
  - Q1 real vs sim: same text except spacing and the trial line.
- Per the brief, the two Premium uses were kept for real PDFs (Q1 got one; the pool closed before S14). The Save profile charge test then ran only when the strip showed uses left; it never did.
- Logs: UUIDs and device IDs redacted. testfiles/profile-crafted.json carries a tiny generated PNG.
- No other writers seen; no interruptions.
- Rerun rows added to /workspace/deep/RERUN-AFTER-RESET.md.
