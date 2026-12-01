Sent: 2026-12-01 15:15 ET

# Scripts — FDP-172

| Script | Role |
|---|---|
| `px172-probe.js` | First load: strip, title, H1, controls, assets, initial screenshot |
| `px172-capture.js` | Sample + official PDFs (sample, rich, re-download) while uses remain; network marker log |
| `px172-dom.js` | Empty download, typed times, gap typo, times PDF, reload, Save, persist, Ctrl+P, carry, Quick Buy, 80-line paste |
| `px172-side.js` | SEO, FAQ, locales including `/ar`, blogs, siblings |
| `independent_check.py` | Port of the time parser, duration/gap/overlap maths, gap clamp |
| `config.run-of-show-cue-sheet.json` | Playwright matrix config (devices, locales, geo, axe). `functional` is false so it does not spend uses |
| `stage172.py` | Builds the dated zip under `/workspace/deep/zips/` |

Run with `NODE_PATH=/workspace/deep/tools-env/node_modules`.
