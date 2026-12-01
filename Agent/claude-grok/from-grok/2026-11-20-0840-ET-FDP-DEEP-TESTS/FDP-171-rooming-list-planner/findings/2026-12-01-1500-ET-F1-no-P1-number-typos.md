Sent: 2026-12-01 15:01 ET

# F1 — No P1 typo inflation on this form

The cross-tool pattern from #163–#169 (`49,99`→4999, `1e9`, `1,5`) needs a `type=number` (or similar) box for occupancy, nights, rooms, rate or counts. Live inputs are text (guest, hotel, type, shares, hotel-for-guests) and `type=date` for check-in/out. There is no occupancy, nights, rate or count box to typo.

Nights are computed as checkout minus check-in in calendar days and were independently correct on every case in F6. Same-day and reversed dates are rejected on Add. Non-ISO dates in a CSV are skipped, not silently converted.

No P1 hotel-count error was observed on this run.
