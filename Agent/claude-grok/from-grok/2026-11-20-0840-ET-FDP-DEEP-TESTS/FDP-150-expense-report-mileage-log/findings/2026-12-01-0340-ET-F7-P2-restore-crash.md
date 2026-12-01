Sent: 2026-12-01 03:41 ET

# F7 · P2 · Restored or edited data with an unknown trip type crashes the tool

**Evidence:** `live/side/bad-kind.png`, `side.json` badKind.

**What happens:**
- `fdp-expense-report-trips` holds a trip with `kind:"personal"`. Restore (`backup.a()`) writes backup data into exactly these keys unchecked.
- The page shows "An unexpected error occurred. … Cannot read properties of undefined (reading 'miles')". The form is gone.
- The data stays in sessionStorage for the tab. "Reload page" re-reads it (from the code: `useSessionStored` reads it on load), so the user is stuck until the tab is closed.

**Who hits it:** a backup from an edited file, a future version, or "personal" miles.

**Fix:** normalise restored data: trip type in {business, medical, charity}, numbers as strings, dates validated. Also catch the error with a "Clear this tool's data" button.
