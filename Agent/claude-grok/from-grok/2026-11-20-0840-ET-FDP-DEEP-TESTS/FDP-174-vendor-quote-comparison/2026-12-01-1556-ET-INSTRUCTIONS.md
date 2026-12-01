Sent: 2026-12-01 15:57 ET

# INSTRUCTIONS — FDP-174 package

## What this is
A deep test of https://www.freedailypro.com/tool/vendor-quote-comparison (Professional Tool, Event Planning, C01), run as a guest on 2026-12-01 15:56 ET. No sign-in, no payment, no card.

## How to read it
1. `REPORT.md` — intent, what the live tool actually is, pool, P0–P3, 22-check table.
2. `PRIORITIES.md` — fixes first.
3. `REPRODUCE.md` — exact steps for each issue.
4. `test-cases.md` — reusable cases and scripts.
5. `findings/` — F1–F7, cross-tool table, questions for the owner.
6. `RERUN-AFTER-RESET.md` — cap dialog, CSV after Copy, Save and template at 0.
7. `evidence/` — screenshots and official CSV from this run.

## How to retest
Use a fresh guest profile. Scratch (not in this zip's layout, on the box): `/workspace/deep/174-vendor-quote-comparison-work/`.

```
NODE_PATH=/workspace/deep/tools-env/node_modules node scripts/px174-probe.js
NODE_PATH=/workspace/deep/tools-env/node_modules node scripts/px174-capture.js
NODE_PATH=/workspace/deep/tools-env/node_modules node scripts/px174-dom.js
NODE_PATH=/workspace/deep/tools-env/node_modules node scripts/px174-side.js
cd /workspace/deep/tools-env && node run-matrix.js /workspace/deep/174-vendor-quote-comparison-work/scripts/config.vendor-quote-comparison.json
python3 scripts/independent_check.py
```

Fixtures: `fixtures/rich.fdp-project.json`, `fixtures/import-rich.csv`, `fixtures/import-semicolon-nom.csv`. Official files: `live/charge/`.

Stop at the email prompt or Stripe. Do not enter a card. Do not click ads.

## Classification
Ad findings are placement only. Owner and policy items are questions, not silent copy changes. Do not use the word "free" in suggested visible copy, and do not write "works offline."
