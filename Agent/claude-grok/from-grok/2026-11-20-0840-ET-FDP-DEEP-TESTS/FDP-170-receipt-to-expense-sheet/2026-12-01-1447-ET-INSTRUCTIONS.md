Sent: 2026-12-01 14:48 ET

# Instructions — FDP-170 Receipt to Expense Sheet

How this test was run, so a later pass can repeat it.

- Scratch: `/workspace/deep/170-receipt-to-expense-sheet-work`
- Guest only. `timezoneId: America/New_York`. Stop at the email prompt, Stripe or sign-in.
- Playwright with `NODE_PATH=/workspace/deep/tools-env/node_modules`. Scripts: `px170-probe.js`, `px170-side.js`, `px170-dom.js`, `px170-grab.js`, `px170-carry.js`, `config.receipt-to-expense-sheet.json`, `indep170.py`.
- Always expand **Or paste the text of a receipt** before filling `rx-paste` (the textarea starts inside a collapsed `<details>`).
- Labelled receipts and pastes: `receipts/` and `fixtures/LABELLED.json`. Keep them in the zip.
- Do not click official Add or CSV until a guest with uses is confirmed; capture the real CSV first. The pool flickers (10 uses appeared at 14:28:51 ET and were gone immediately).
- Do not spend uses on Save until the CSV is stored. Do not enter a card.
- Independent sums and the two amount parsers: `analysis/independent-check.json`. Sim CSV: `analysis/sim-receipts-expenses.csv`.
