Sent: 2026-12-01 15:15 ET

# INSTRUCTIONS — FDP-172 package

## What this is
A deep test of https://www.freedailypro.com/tool/run-of-show-cue-sheet (Professional Tool, Event Planning, C01), run as a guest on 2026-12-01 15:14 ET. No sign-in, no payment, no card.

## How to read it
1. `REPORT.md` — intent, what the live tool actually is, pool, P0–P3, 22-check table.
2. `PRIORITIES.md` — fixes first.
3. `REPRODUCE.md` — exact steps for each issue.
4. `test-cases.md` — reusable cases and scripts.
5. `findings/` — F1–F7, cross-tool table, questions for the owner.
6. `RERUN-AFTER-RESET.md` — cap dialog, mark exemption, Save at 0.
7. `evidence/` — screenshots and official PDFs from this run.

## How to retest
Use a fresh guest profile. Scratch (not in this zip's layout, on the box): `/workspace/deep/172-run-of-show-cue-sheet-work/`.

```
# probe / official downloads (spends uses)
NODE_PATH=/workspace/deep/tools-env/node_modules node scripts/px172-probe.js
NODE_PATH=/workspace/deep/tools-env/node_modules node scripts/px172-capture.js
NODE_PATH=/workspace/deep/tools-env/node_modules node scripts/px172-dom.js

# side (FAQ, locales, blogs) and matrix (no exports)
NODE_PATH=/workspace/deep/tools-env/node_modules node scripts/px172-side.js
cd /workspace/deep/tools-env && node run-matrix.js /workspace/deep/172-run-of-show-cue-sheet-work/scripts/config.run-of-show-cue-sheet.json

python3 scripts/independent_check.py
```

Fixtures: `fixtures/rich.fdp-project.json`, `fixtures/typed-programme.txt`. Official PDFs: `live/charge/` and `live/dom/run-of-show-times.pdf`.

Stop at the email prompt or Stripe. Do not enter a card. Do not click ads.

## Classification
Ad findings are placement only. Owner and policy items are questions, not silent copy changes. Do not use the word "free" in suggested visible copy, and do not write "works offline."
