Sent: 2026-12-01 14:24 ET

# Instructions — FDP-169 package

## What this is
A deep test of Merchandise Quantity and Order Sheet (https://www.freedailypro.com/tool/merchandise-order-sheet), a Professional Tool in Event Planning (cluster C01). Guest profiles only. Payment was stopped at the Day Pass email prompt.

## How to read it
Start with `REPORT.md` (intent, pool, P0–P3, 22-check table). Then `PRIORITIES.md` and `findings/` (F1–F7, Q). Reproduce steps are in `REPRODUCE.md`. Cases to rerun after the pool resets are in `RERUN-AFTER-RESET.md` and `test-cases.md`.

## How the evidence was made
- Live probes and Playwright: `scripts/px169-probe.js`, `px169-dom.js`, `px169-side.js`, `px169-charge.js`, `px169-sim.js`.
- Independent maths: `scripts/indep169.py`.
- Device / locale / geo / axe matrix: `cd /workspace/deep/tools-env && node run-matrix.js /workspace/deep/169-merchandise-order-sheet-work/scripts/config.merchandise-order-sheet.json` (about 8 minutes). Results under `evidence/matrix`.
- Scratch work on the box: `/workspace/deep/169-merchandise-order-sheet-work`.

NODE_PATH for Playwright scripts: `/workspace/deep/tools-env/node_modules`. Use `waitUntil: 'domcontentloaded'`.

## Modes
- **real** = a browser on the live page. Official PDF / CSV / Copy were **not** captured with uses (pool at 0). Cap dialogs, typo boxes, pack/MOQ, sample, guest heads, the budget button, carry, Ctrl+P and Quick Buy are real.
- **sim-module** = the site's own `csvParse` and `reportPdf` run in a live page; files are unmarked and labelled sim-module.
- **independent** = Python maths that does not import the site bundle.

Do not treat sim-module files as a trial download.

## Constraints that still apply
No Admin, no ads clicked, no card, no sign-in. Do not use the word "free" in new visible copy, and do not say the tool "works offline." Do not put personal names in new files. Sent reports are frozen; a correction is a new -v2 file.
