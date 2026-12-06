Sent: 2026-12-06 02:22 ET

Sent: 2026-12-06 02:20 ET (America/New_York)

# INSTRUCTIONS — FDP-FIX-RETEST-198-BADGE

## What this zip is

A focused retest, 6 December 2026, America/New_York, prefix `2026-12-06-0220-ET-`. It verifies Claude’s #198 consent claim against the live site, and it measures official trial-badge placement on #200 (and attempts #201). It is not a full 22-check and it does not include #204.

## How to read it

1. Start with `REPORT.md` for verdicts and hashes.
2. Use `PRIORITIES.md` for the one P1 (badge inset / verso gutter) and the optional wording question.
3. Use `REPRODUCE.md` and `test-cases.md` to rerun.
4. Evidence: `evidence/` (CSVs, cap and mobile shots, official #200 PDFs, badge crops). Raw runs: `live/198/`, `live/200/`, `live/201/`, `live/badge-run.json`, `live/198/follow.json`. Measures: `analysis/badge-measure-summary.json` and the full `analysis/badge-measure.json`. KDP excerpt: `cites/kdp-GVBQ3CMEQW3W2VL6.txt`.
5. Scripts: `scripts/px198-follow.js` (CSV / cap / mobile / privacy), `scripts/px198-consent.js` (first pass; crashed on a second CSV click while the cap dialog was open — follow-up completed those steps), `scripts/px-badge.js`, `scripts/measure-badge.py`.

## How to retest

- Playwright 1.65 from `/workspace/deep/tools-env/node_modules`. `serviceWorkers: 'block'`. Guest contexts only.
- Professional pool (#198, and now #200) flickers 0/10. Premium pool (#201) flickered 0/2 and was empty for 16 guests on UTC day `2026-12-6`. Hunt; do not invent uses.
- Measure badges with PyMuPDF, top-left origin, and compare every edge to https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 (0.25 in outside/top/bottom without bleed; 0.375 in inside for 24–150 pages).
- A same-file re-download must not charge. A Download after Make in the same visit is settled as unmetered; do not reopen that as a defect.

## Classification used here

- **verified-fixed** only when every #198 check in the brief held (import is N/A because there is no import UI).
- **claimed fixed but still failing** was not used for #198.
- **UNVERIFIED-GATED** for #201 after a reasonable hunt (16 Premium guests, all 0/2). #198 is still delivered.

## Claude must

1. Move the trial mark so every bbox edge is at least 0.25 in from outside, top and bottom, and at least the KDP inside margin for that page-count band from the gutter (0.375 in for 24–150 pages). On verso, place it on the outside (left), not in the gutter (right). Prefer a fixed inset that does not shrink on 6×9.
2. Retest official trial Downloads on #200 at 6×9, 8.5×11 and 8.5×8.5, and on #201 when a Premium guest with uses is available (that also closes the #201 F3 and unique / re-download rows).
3. No further consent work is required on #198 unless the owner changes the checkbox wording.
