Sent: 2026-12-01 12:31 ET

# Instructions (FDP-162)

- Read REPORT.md (the 22 checks are near the end), then PRIORITIES.md, findings/ and RERUN-AFTER-RESET.md.
- Modes:
  - **real** = the unpatched page as a guest (pool state per row in REPORT). Real downloads ran when the pool gave a guest 10 uses (12:20:50 and 12:29:32 ET).
  - **sim-module** = the site's own `programmePdf` module (parser `p` and PDF builder) imported into a live page. No gate and no save step run, so no use is charged and sim files carry no mark.
  - **dom** = values on the real page (alerts, preview image, dialogs, storage, reload, sample, carry-over).
  - **indep** = `scripts/indep162.py`.
  - **predicted** = the badge drawn from the site's stamp geometry (`scripts/badge162.py`).
- No sign-in, no card, nothing paid, no ads clicked. Quick Buy stopped at the email prompt.
- Retest: REPRODUCE.md; scripts in scripts/ (see README).
