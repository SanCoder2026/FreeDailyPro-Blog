Sent: 2026-12-01 11:57 ET

# Instructions (FDP-161)

- Read REPORT.md (the 22 checks are near the end), then PRIORITIES.md, findings/ and RERUN-AFTER-RESET.md.
- Modes:
  - **real** = the unpatched page as a guest (pool state per row in REPORT).
  - **sim-module** = the site's own `ListingFlyer` module served again at `?sim` with its internal functions exported, imported into a live page. That gives the flyer builder, payment, $/sq ft, wording check, missing-field check and the photo shrinker. Photos go through the site's own shrinker. No gate and no save step run, so no use is charged and sim files carry no mark.
  - **dom** = values on the real page (price hint, payment, wording flags, cap dialog, storage, reload).
  - **indep** = `scripts/indep161.py`.
  - **predicted** = the badge drawn from the site's stamp geometry (`scripts/badge161.py`).
- No sign-in, no card, nothing paid, no ads clicked. Quick Buy stopped at the email prompt.
- Retest: REPRODUCE.md; scripts in scripts/ (see scripts-README.md); photo fixtures from `scripts/mkfix161.py`.
