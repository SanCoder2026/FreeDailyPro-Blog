Sent: 2026-12-01 13:56 ET

# Instructions — FDP-167 package

## What this is
A deep test of Event Profit Ledger (https://www.freedailypro.com/tool/event-profit-ledger), a Professional Tool in Event Planning (cluster C01). Guest profiles only. Payment was stopped at the Day Pass email prompt.

## How to read it
Start with `REPORT.md` (intent, pool, P0–P3, 22-check table, case matrix). Then `PRIORITIES.md` and `findings/` (F1–F7, Q). Reproduce steps are in `REPRODUCE.md`. Cases to rerun after the pool resets are in `RERUN-AFTER-RESET.md` and `test-cases.md`.

## How the evidence was made
- Live probes and Playwright: `scripts/px167-probe.js`, `px167-dom.js`, `px167-openfix.js` (corrected `taxType: "sales_tax"` Opens), `px167-side.js`, `px167-charge.js`, `px167-sim.js`.
- Independent maths: `scripts/indep167.py`.
- Device / locale / geo / axe matrix: `cd /workspace/deep/tools-env && node run-matrix.js /workspace/deep/167-event-profit-ledger-work/scripts/config.event-profit-ledger.json` (about 8 minutes). Results under `evidence/matrix`.
- Scratch work on the box: `/workspace/deep/167-event-profit-ledger-work`.

NODE_PATH for Playwright scripts: `/workspace/deep/tools-env/node_modules`. Use `waitUntil: 'domcontentloaded'`.

A first Open of crafted files used `taxType: "sales"`, which the project schema rejects (`none` / `sales_tax` / `vat` / `gst` only). Those earlier $1,960.00 cards are **not** a product bug. Use `fixtures/*-st.fdp-project.json` and `rich-salestax.fdp-project.json`.

## Modes
- **real** = a browser on the live page. Official PDF/CSV/Excel/Copy were **not** captured with uses (pool at 0). Cap dialogs, preview, sample, typo boxes, Ctrl+P and carry are real.
- **sim-module** = the site's own modules run in a live page; files are unmarked.
- **independent** = Python maths that does not import the site bundle.

## Constraints that still apply
No Admin, no ads clicked, no card, no sign-in. Do not use the word "free" in new visible copy, and do not say the tool "works offline." Do not put personal names in new files. Sent reports are frozen; a correction is a new -v2 file.
