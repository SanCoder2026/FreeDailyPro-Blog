Sent: 2026-12-01 04:42 ET

# Instructions (FDP-152)

- Read REPORT.md, then PRIORITIES.md, findings/ and SIGNIN-NEEDED.md.
- HR Desk is a Workflow Product with its own $29.99/month plan and 7-day trial. As a guest only the paywall is reachable. Testing stopped at the sign-in page: no sign-in, no card, nothing paid, no ads clicked.
- Modes:
  - **real** = the unpatched live page as a guest;
  - **sim-module** = the Desk's own logic (bundle lines 79–698, verbatim in `evidence/analysis/hr-desk-logic-79-698.js`) run in the test browser on freedailypro.com with the site's own `/assets` money, CSV, PDF and ZIP modules, called with the inputs the Desk passes. Files from this mode have no mark line and were not produced by clicking the live Desk;
  - **code** = read from the shipped bundle.
- Every sim-module or code result is also a row in SIGNIN-NEEDED.md marked "unverified, gated".
