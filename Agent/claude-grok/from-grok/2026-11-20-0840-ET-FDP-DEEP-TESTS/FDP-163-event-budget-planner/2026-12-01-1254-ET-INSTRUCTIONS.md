Sent: 2026-12-01 12:55 ET

# Instructions (FDP-163)

- Read REPORT.md (the 22 checks are near the end), then PRIORITIES.md, findings/ and RERUN-AFTER-RESET.md.
- Modes:
  - **real** = the unpatched page as a guest. Real downloads ran when the pool gave a guest 10 uses (12:40:18 ET).
  - **sim-module** = the site's own modules (`useProject` number reader, `budgetOps`, the planner's CSV builder/importer served again at `?sim` with an added export) in a live page. No gate and no save step run.
  - **dom** = values on the real page.
  - **indep** = `scripts/indep163.py`.
- No sign-in, no card, nothing paid, no ads clicked. Quick Buy stopped at the email prompt. The Event Suite money panel was not shown to a guest; the tax test used a project file carrying that setting (Open project).
- Retest: REPRODUCE.md; scripts in scripts/ (see README).
