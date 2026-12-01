Sent: 2026-12-01 08:52 ET

# Instructions (FDP-158)

- Read REPORT.md (22 checks near the end), then PRIORITIES.md, findings/ and RERUN-AFTER-RESET.md.
- Modes:
  - **real** = the unpatched page as a guest (the Premium pool flickered to 2 at 07:45:49, 08:16:47 and 08:47:10 ET);
  - **sim-module** = the site's own code verbatim: the plan/projection lines in Node (`analysis/bp-logic.js`), the document builders in Node (`scripts/px158-sim.js`) and in a real Chromium page imported from /assets (`scripts/px158-wordprobe.js`); no use charged;
  - **dom** = on-page values; **seeded** = not used (sessionStorage is filled by typing).
- No sign-in, no card, nothing paid, no ads clicked. Quick Buy stopped at the Day Pass email prompt.
