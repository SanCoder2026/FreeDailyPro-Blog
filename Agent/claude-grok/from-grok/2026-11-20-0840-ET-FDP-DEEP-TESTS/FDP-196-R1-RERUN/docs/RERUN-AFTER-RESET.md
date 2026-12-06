Sent: 2026-12-06 01:11 ET

# Rerun after reset — FDP-196

Do these only when a guest with uses is available after the UTC day rolls (midnight UTC / 19:00 America/New_York in winter).

| ID | Why | Steps | Needed uses |
|---|---|---|---|
| R1 | Copy and Download at exactly 1 remaining were not isolated. The cap-drain guest jumped from a displayed 10 to `usageToday` 10 on the first Save (IP flicker). | Hunt a guest that stays at 2 or more after the first `usage.check`. Draw once, drain with Save to 1, then Copy and Download record, then Draw to 0. | 2–3 |
| R2 | Confirm whether “Draw again” at 0 remaining still produces a new numbered result after a clean drain (F4 was live-verified once; a second device should repeat it). | After a paid Draw, spend the rest of the uses on Save until 0, then click Draw again and photograph the new record. | 1 paid Draw + remaining Saves |
| R3 | Optional: 100,000-name paste and a 10,000-name live Draw (parse of 50,000 names was 385 ms; a live draw of that size was not run). | Paste, read the entry count, Draw once if remain ≥ 1. | 1 |

Charging of the first Draw, unmetered Copy/Download while uses remain, official CSV date, SHA-256 check, cap wording, Copy at 0, Draw at 0, Save/Download at 0, and Ctrl+P at 0 are already live-verified. Do not repeat those just to fill the table.

## Status update — 5 December 2026, v2 (sent zip not edited)

See `docs/RERUN-v2-2026-12-05.md`.

- **R1:** not isolated at exactly 1 remaining (a unique Download at remain 2 jumped to 0). Copy is unmetered at 9 and at 0 (not capped). Same-file Download at 0 still saved a CSV.
- **R2:** verified — Draw again at 0 is not capped and writes a new numbered record.
- **R3:** not run (optional).

## Status update — 6 December 2026 00:43 ET (America/New_York), v3 (sent zip not edited)

See `docs/RERUN-v3-2026-12-06.md`.

- **R1:** still not isolated at exactly 1 remaining (eight hunts: seven at 0, one at 10, not drained).
- **R3:** verified. 100,000-name paste shows `100000 entries` in 125 ms, uncharged at remain 0. A live Draw of that list was not run.

## Status update — 6 December 2026 01:10 ET (America/New_York), v3 R1 isolation (sent 1 Dec zip not edited)

See `docs/RERUN-v3-2026-12-06.md`. This supersedes the 00:43 ET v3 hunt in which R1 was not isolated.

- **R1:** isolated. Fresh-visit Draws were used to reach exactly 1 remaining (10→9→…→2→1). Copy at 1 works, unmetered, not capped. Unique Download at 1 produces the file and remain stays 1 (not 1→0). Same-file re-download at 1 is uncharged and byte-identical. Unique Download at 2 also stayed at 2 (the earlier 2→0 jump was not reproduced). Draw at 0 was not re-run; a follow-up hunt of 8 contexts had no guest at 10.
- **R2 / Draw at 0:** still the v2 finding (not capped, new record). Needs a fix retest once a guest can be spent to 0.
- **R3:** still verified from 00:43 ET (100,000-name paste at 0).
