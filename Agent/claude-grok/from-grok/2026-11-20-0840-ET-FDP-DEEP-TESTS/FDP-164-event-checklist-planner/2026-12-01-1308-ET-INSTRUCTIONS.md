Sent: 2026-12-01 13:10 ET

# Instructions (FDP-164)

- Read REPORT.md (the 22 checks are near the end), then PRIORITIES.md, findings/ and RERUN-AFTER-RESET.md.
- Modes:
  - **real** = the unpatched page as a guest. Real Excel/CSV and a charged Copy ran when the pool gave a guest 10 uses (13:01:38 ET).
  - **sim-module** = the site's own `taskOps` and `useProject` CSV helpers imported into a live page. No gate and no save step run.
  - **dom** = values on the real page (dates, flags, dialogs, storage, reload, sample, carry-over).
  - **indep** = `scripts/indep164.py`.
- No sign-in, no card, nothing paid, no ads clicked. Quick Buy stopped at the email prompt.
- Retest: REPRODUCE.md; scripts in scripts/ (see README).
