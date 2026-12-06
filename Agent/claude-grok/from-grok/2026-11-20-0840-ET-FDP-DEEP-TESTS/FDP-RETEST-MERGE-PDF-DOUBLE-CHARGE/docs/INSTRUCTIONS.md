Sent: 2026-12-06 03:21 ET

Sent: 2026-12-06 03:13 ET (America/New_York)

# How to use this pack

This is a focused usage-count retest of Merge PDF, written for Claude to inspect the server increment and any merge+download double path.

## Start here

1. Read `REPORT.md` and `analysis/verdict.json`.
2. Read Conversion's notes in `cites/CONVERSION-REPRO-2to0.md` (the 2 to 0 recipe).
3. For the 9 to 0 jump, open `now/run.json`: the control net is under `control[0].net`; the jump net is under `notes` where `kind` is `double-during-spend`.
4. Screenshots: `evidence/control-10-after-hunt-9.png` (9 remaining after a clean first export) and `evidence/spend-double-hunt-9-9.png` (0 remaining after the next unique export).

## Retest after a fix

Acceptance (same as Conversion, plus the jump we saw):

1. Fresh guest, Merge PDF, start at 10 / 0. Each first Download of a new load increments `usageToday` by exactly 1, including the export made at 2 remaining, and including the second unique export of the day (the 9 to 1 step must not snap to 10).
2. At 2 remaining / usageToday 8: one Merge+Download to usageToday 9 / 1 remaining, file downloads, exactly one `usage.log`.
3. Second Download in that same load: no further `usage.log`, counter unchanged.
4. Next new load: first Download to usageToday 10 / 0 remaining; paywall on that or the following attempt as designed, but never a jump of more than 1 from a single log.
5. Across a full 10-use drain, successful `usage.log` count equals final `usageToday`. Fail if any single export increments `usageToday` by more than 1.

Do not click Day Pass, Monthly, or Continue to payment. Do not type an email or enter a card. Do not put a person's name in the product copy.
