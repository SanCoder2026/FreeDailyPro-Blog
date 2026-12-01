Sent: 2026-12-01 15:43 ET

# Scripts — FDP-173

| Script | Role |
|---|---|
| `px173-probe.js` | First load: strip, title, H1, controls, assets, initial screenshot |
| `px173-capture.js` | Sample + official PDF, CSV, re-PDF, Copy, find-your-table, table cards while uses remain; network marker log |
| `px173-dom.js` | First typo/auto pass (contaminated: evaluate typo left Tables/Seats empty; do not use auto numbers from `dom.out`) |
| `px173-dom2.js` | Clean typo (React-aware typing), auto, determinism, over-capacity, Copy+usage, Save, reload, Ctrl+P, carry, import, Quick Buy |
| `px173-side.js` | SEO, FAQ, locales including `/ar`, blogs, siblings, find-your-table.html |
| `independent_check.py` | Eligible / headcount / free-seat maths and typo clamp `Y(n, default, lo, hi)` |
| `config.seating-chart-planner.json` | Playwright matrix config (devices, locales, geo, axe). `functional` is false so it does not spend uses |
| `stage173.py` | Builds the dated zip under `/workspace/deep/zips/` |

Run with `NODE_PATH=/workspace/deep/tools-env/node_modules`.
