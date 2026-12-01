Sent: 2026-12-01 04:27 ET

# Instructions (FDP-151)

- Read REPORT.md, then PRIORITIES.md and findings/.
- Modes:
  - **real** = an unpatched page, with a download only if the Premium pool allows it;
  - **sim-patched** = in the test browser only, `logUsageNow` is wrapped so the tool's own builders run. The file is taken from the Blob before the site's download helper, so there is no mark line; the helper itself still refused at 0 uses;
  - **dom** = on-page values;
  - **seeded** = the page's own storage keys written before load.
- RERUN-AFTER-RESET.md lists what still needs real files.
- No sign-in, no card, nothing paid, no ads clicked.
