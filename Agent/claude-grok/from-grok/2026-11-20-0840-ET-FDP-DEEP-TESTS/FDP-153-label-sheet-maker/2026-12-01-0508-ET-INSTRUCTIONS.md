Sent: 2026-12-01 05:09 ET

# Instructions (FDP-153)

- Read REPORT.md (22 checks at the end), then PRIORITIES.md, findings/ and RERUN-AFTER-RESET.md.
- Modes:
  - **real** = the unpatched page as a guest (one real PDF when the pool flickered to 10);
  - **sim-module** = the site's own `labelPdf` module, called in the test browser on freedailypro.com with the options the page passes (no mark line, no use charged);
  - **dom** = on-page values;
  - **seeded** = the page's own session keys written before load.
- No sign-in, no card, nothing paid, no ads clicked. Quick Buy stopped at the email prompt.
