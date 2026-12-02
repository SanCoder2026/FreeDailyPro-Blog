Sent: 2026-12-01 19:56 ET

# How to unpack and read this pack

This pack is the deep test of Event Tax Summary (`event-tax-summary`), a Premium Application in Event Planning on FreeDailyPro (part of Event Suite).

The zip root is `FDP-193-event-tax-summary-YYYY-MM-DD/`. Every file name is prefixed with the pack timestamp (`YYYY-MM-DD-HHMM-ET-`). Read `REPORT.md` first, then `PRIORITIES.md`, then the findings. Official downloads sit under `evidence/official/`. Screenshots under `evidence/` were compressed to JPEG for size; official PDF/CSV and the Ctrl+P PDF are stored raw.

Times in the report are America/New_York unless a source timestamp already carries its own zone, in which case it was converted. The official PDF’s “Prepared” date is taken from `toISOString()` (UTC).

Tests stopped at the email prompt, Stripe, or sign-in. No card was entered.
