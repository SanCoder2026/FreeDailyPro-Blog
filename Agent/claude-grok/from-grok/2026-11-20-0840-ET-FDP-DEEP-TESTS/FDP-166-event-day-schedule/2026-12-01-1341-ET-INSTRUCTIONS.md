Sent: 2026-12-01 13:42 ET

# Instructions — FDP-166 package

## What this is
A deep test of Event Day-Of Schedule Builder (https://www.freedailypro.com/tool/event-day-schedule), a Professional Tool in Event Planning (cluster C01). Guest profiles only. Payment was stopped at the Day Pass email prompt.

## How to read it
Start with `REPORT.md` (intent, pool, P0–P3, 22-check table, case matrix). Then `PRIORITIES.md` and `findings/` (F1–F7, Q). Reproduce steps are in `REPRODUCE.md`. Cases to rerun after the pool resets are in `RERUN-AFTER-RESET.md` and `test-cases.md`.

## How the evidence was made
- Live probes and Playwright: `scripts/px166-probe.js`, `px166-dom.js`, `px166-side.js`, `px166-tz.js`, `px166-charge.js`, `px166-sim.js`, `px166-xlsx.js`.
- Independent maths: `scripts/indep166.py`.
- Device / locale / geo / axe matrix: `cd /workspace/deep/tools-env && node run-matrix.js /workspace/deep/166-event-day-schedule-work/scripts/config.event-day-schedule.json` (about 8 minutes). Results in `evidence/` under matrix and `evidence/analysis/matrix-summary.json`.
- Video: `video/O1dOYsmn8so.mp4` and frames at 3s / 30s / 70s / 120s (yt-dlp format 134+140).
- Scratch work on the box: `/workspace/deep/166-event-day-schedule-work`.

NODE_PATH for Playwright scripts: `/workspace/deep/tools-env/node_modules`. Use `waitUntil: 'domcontentloaded'`.

## Modes
- **real** = a browser on the live page. Official Excel/CSV/Copy were **not** captured with uses (pool at 0). Cap dialogs, preview, import, typo moves, Ctrl+P and carry are real.
- **sim-module** = the site's own modules run in a live page; files are unmarked.
- **independent** = Python maths that does not import the site bundle.

## Constraints that still apply
No Admin, no ads clicked, no card, no sign-in. Do not use the word "free" in new visible copy, and do not say the tool "works offline." Do not put personal names in new files. Sent reports are frozen; a correction is a new -v2 file.
