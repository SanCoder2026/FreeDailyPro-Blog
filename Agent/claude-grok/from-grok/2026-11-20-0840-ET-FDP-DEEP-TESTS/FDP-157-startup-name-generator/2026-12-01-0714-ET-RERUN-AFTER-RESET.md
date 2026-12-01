Sent: 2026-12-01 07:15 ET

# Rerun after the pool resets (FDP-157) 2026-12-01 07:14 ET

The Professional pool flickered at 06:55:28 and 07:02:00 ET; every charge path was captured on the real page. No P0/P1 row is pending.

| # | row | why |
|---|---|---|
| R1 | Copy a name on Safari/WebKit and Firefox with uses left | wrapped `writeText` behaviour per browser |
| R2 | Long-press copy on a real phone at 0 uses | the Ctrl+C gate is a desktop event; check mobile selection copy |
