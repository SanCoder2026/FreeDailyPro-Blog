Sent: 2026-12-05 23:29 ET

# Reproduce

All scripts take `NODE_PATH=/workspace/deep/tools-env/node_modules`. Timezone `America/New_York`. Use `serviceWorkers: 'block'` (this is what kept both this page and name-badge-maker responsive).

```bash
node scripts/px198-probe.js
node scripts/px198-hunt.js
node scripts/px198-follow.js
node scripts/px198-cap.js
```

Official CSV is `live/charge/official-visitor-leads.csv`. Official Letter PDF is `live/charge/official-lead-sheets-letter.pdf`. To rebuild the typo case, open Print sheets, set Pages to `4.200` and Rows to `7.5`, Download PDF; expect 4 pages and 7 rows.

For the #197 v2 Unicode badge: `node /workspace/deep/197-name-badge-maker-work/scripts/px197-rerun-v2.js`.
