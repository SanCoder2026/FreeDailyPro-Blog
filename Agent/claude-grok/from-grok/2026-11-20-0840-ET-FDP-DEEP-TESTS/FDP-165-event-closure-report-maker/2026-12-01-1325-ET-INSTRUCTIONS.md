Sent: 2026-12-01 13:26 ET

# Instructions (FDP-165)

- Read REPORT.md (the 22 checks are near the end), then PRIORITIES.md, findings/ and RERUN-AFTER-RESET.md.
- Modes:
  - **real** = the unpatched page as a guest. Preview, sample, Open, cap dialogs, Ctrl+P and carry were captured at 0 uses. No real trial PDF was captured (the pool stayed at 0).
  - **sim-module** = the site's own statement, tax, heads and `reportPdf` helpers imported into a live page. No gate and no stamp.
  - **dom** = values on the real page.
  - **indep** = `scripts/indep165.py`.
- No sign-in, no card, nothing paid, no ads clicked. Quick Buy stopped at the email prompt.
- Retest: REPRODUCE.md; scripts in scripts/ (see README). Charging with uses: RERUN-AFTER-RESET.md.
