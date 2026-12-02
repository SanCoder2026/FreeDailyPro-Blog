Sent: 2026-12-01 20:30 ET

# Scripts — FDP-196

| Script | What it does |
|---|---|
| `scripts/px196-probe.js` | Open the tool, capture SEO, hero, inputs, sample, FAQ, JS (picker, RNG, CSV, project). |
| `scripts/px196-hunt.js` | Hunt a guest with uses; official Draw, Copy, Download, 12 rapid re-downloads, Draw again, Save project. |
| `scripts/px196-follow.js` | Winner typo notices, edges, dedupe/tickets, XSS, sample and guest list, reload, 10k/50k parse, carry, locales, overflow. |
| `scripts/px196-cap.js` | Drain / cap at 0 for Copy, Download, Draw, Save; Chromium print-to-PDF. |
| `scripts/stats-rng.mjs` | Replay the shipped rejection-sampling RNG and picker; chi-square tests; parse and N() cases. |
| `scripts/stage196.py` | Redact secrets, prefix files, write the zip under `/workspace/deep/zips/`. |

Scratch work lives in `/workspace/deep/196-giveaway-winner-picker-work/`. Do not ship `passKey` values or raw `deviceId` scopes.
