Sent: 2026-12-01 04:42 ET

# F5 (P2): "Remove this person" erases their issued-document record (code + sim-module) 2026-12-01 04:42 ET

- The button removes the person **and every issued-document entry for them**. It has no confirm, no undo and no activity-log line.
- The page's own Tips say "Remove a person from the roster when they leave". The guide post says "If an audit asks which documents were issued for a hire, the log CSV is the answer".
- Following the Tips therefore deletes the leaver's offer letters and pay stubs from `issued-documents.csv`, and from YTD sums if they are re-added. The "End date" field exists but does nothing.
- The Issued list shows only the latest 30 (the CSV has all).

Fix:
- add a confirm;
- add a "Mark as left" state that uses End date and keeps the record;
- log removals in the activity log.
