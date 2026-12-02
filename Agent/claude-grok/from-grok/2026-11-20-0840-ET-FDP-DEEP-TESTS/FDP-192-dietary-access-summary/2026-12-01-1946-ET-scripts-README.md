Sent: 2026-12-01 19:47 ET

# Scripts

All scripts live in `scripts/` of the scratch tree. They are Playwright or Python helpers for a guest session. They do not sign in, do not enter a card, and stop at an email or payment prompt.

- `math192.py` — independent recompute of `dietaryOps-BtVuUmDq.js` (`x` / `A` / `G`): guest filters, note splitting, category regexes, plus-ones, severe flags, food-sheet and access-list lines. Asserts the Sample offsite counts and the official blog’s 15-seat example.
- `px192-probe.js` — first live read, JS save, SEO, privacy posts, sample screenshot. Opened at 10 remaining.
- `px192-follow.js` — official sample PDF/CSV/Copy (names off and on), filter matrix, blog 15-seat and edge-case project patches, typo/Unicode official files, Save, Ctrl+P, Day Pass email prompt (stopped), overflow, locales.
- `px192-rapid-cap.js` — 12 rapid CSV clicks plus a slower drain, then Copy / Save / PDF. Opened at 10 remaining; after 27 CSV files remain was still 9.
- `stage192.py` — builds the zip under `/workspace/deep/zips/`. Official PDF/CSV are stored byte-exact (`.csv` is treated as raw). Save-project `passKey`, device ids and UUIDs are redacted. The owner’s personal name is stripped if it appears.
