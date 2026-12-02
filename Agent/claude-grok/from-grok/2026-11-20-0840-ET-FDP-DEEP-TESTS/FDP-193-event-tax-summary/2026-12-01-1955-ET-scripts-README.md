Sent: 2026-12-01 19:56 ET

# Scripts

All scripts live in `scripts/` of the scratch tree. They are Playwright or Python helpers for a guest session. They do not sign in, do not enter a card, and stop at an email or payment prompt.

- `math193.py` — independent recompute of `taxSummaryOps` / `budgetOps` gross / `statementOps` tax, using a JS `Math.round` two-decimal helper. Asserts the Sample offsite totals and the official blog’s 300-person GBP example, and compares the stage-hire fix under exclusive vs inclusive tax.
- `px193-probe.js` — first live read, JS save, SEO, privacy posts, sample screenshot. Opened at 0 remaining.
- `px193-follow.js` — cap at 0, Copy at 0, Save at 0, Ctrl+P, Day Pass email (stopped), uncharged blog and edge matrix, overflow, locales.
- `px193-official.js` — third profile opened at 2 remaining and captured official Copy, PDF and CSV.
- `stage193.py` — builds the zip under `/workspace/deep/zips/`. Official PDF/CSV are stored byte-exact (`.csv` is treated as raw). Device ids and UUIDs are redacted. The owner’s personal name is stripped if it appears.
