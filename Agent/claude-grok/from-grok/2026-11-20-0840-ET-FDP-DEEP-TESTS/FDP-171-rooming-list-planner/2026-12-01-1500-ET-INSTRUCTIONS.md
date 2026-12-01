Sent: 2026-12-01 15:01 ET

# Instructions — FDP-171 Rooming List Planner

- Scratch: `/workspace/deep/171-rooming-list-planner-work`
- Guest only. `timezoneId: America/New_York`. Stop at the email prompt, Stripe or sign-in.
- Playwright with `NODE_PATH=/workspace/deep/tools-env/node_modules`. Scripts: `px171-probe.js`, `px171-side.js`, `px171-capture.js`, `px171-copy.js`, `px171-dom.js`, `config.rooming-list-planner.json`, `stage171.py`.
- Official files from the first capture are under `live/charge/` (`rooming-list.pdf`, `rooming-list-redownload.pdf`, `rooming-list.csv`, `rooming-template.csv`, `block-request.txt` / `copy.json`).
- Fixtures: `fixtures/rich.fdp-project.json` and the import CSVs. Keep them in the zip.
- Independent sums: `analysis/independent-check.json`.
- The Professional pool flickered (a later context saw 10 remaining after uses in an earlier one). Record the strip in the same profile as the click you are measuring.
