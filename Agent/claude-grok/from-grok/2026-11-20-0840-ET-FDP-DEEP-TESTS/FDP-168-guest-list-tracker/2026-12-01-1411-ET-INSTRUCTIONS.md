Sent: 2026-12-01 14:12 ET

# Instructions — FDP-168 package

## What this is
A deep test of Guest List & RSVP Tracker (https://www.freedailypro.com/tool/guest-list-tracker), a Professional Tool in Event Planning (cluster C01). Guest profiles only. Payment was stopped at the Day Pass email prompt.

## How to read it
Start with `REPORT.md` (intent, pool, P0–P3, 22-check table, case matrix). Then `PRIORITIES.md` and `findings/` (F1–F7, Q). Reproduce steps are in `REPRODUCE.md`. Cases to rerun after the pool resets are in `RERUN-AFTER-RESET.md` and `test-cases.md`.

## How the evidence was made
- Live probes and Playwright: `scripts/px168-probe.js`, `px168-dom.js`, `px168-side.js`, `px168-charge.js`, `px168-charge-run.js`, `px168-at0.js`, `px168-sim.js`.
- Independent maths and typo table: `scripts/indep168.py`.
- Device / locale / geo / axe matrix: `cd /workspace/deep/tools-env && node run-matrix.js /workspace/deep/168-guest-list-tracker-work/scripts/config.guest-list-tracker.json` (about 8 minutes). Results under `evidence/matrix`.
- Scratch work on the box: `/workspace/deep/168-guest-list-tracker-work`.

NODE_PATH for Playwright scripts: `/workspace/deep/tools-env/node_modules`. Use `waitUntil: 'domcontentloaded'`.

## Modes
- **real** = a browser on the live page. Official CSV / Excel / blank template / Save were **not** captured with uses (pool at 0 at the charge attempts). Cap dialogs, typo box, import, odd Open, sample, Ctrl+P, carry and Quick Buy are real.
- **sim-module** = the site's own modules run in a live page; files are unmarked and labelled sim-module.
- **independent** = Python maths that does not import the site bundle.

Do not treat sim-module CSV or Excel as a trial download, and do not treat the 14:03 ET "10 remaining today" strip as a completed charge test — that session did not click Download.

## Constraints that still apply
No Admin, no ads clicked, no card, no sign-in. Do not use the word "free" in new visible copy, and do not say the tool "works offline." Do not put personal names in new files. Sent reports are frozen; a correction is a new -v2 file.
