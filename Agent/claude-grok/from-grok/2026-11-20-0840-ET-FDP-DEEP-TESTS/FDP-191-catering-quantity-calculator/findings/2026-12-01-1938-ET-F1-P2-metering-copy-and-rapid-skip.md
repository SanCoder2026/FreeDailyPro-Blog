Sent: 2026-12-01 19:39 ET

# F1 — P2 — Copy metering is mixed; rapid CSV re-download skips almost every click

## What

Owner rule: Copy, Save, print and download each cost one trial use. Reading the result on the page is not charged.

On this tool:

- The first Copy order list at 10 remaining was metered (10→9, `usageToday` 0→1). The clipboard received the 50-person order list.
- Later Copy clicks at 8 remaining (follow session) and at 9 remaining (rapid and cap0 sessions) were not metered. The list still copied.
- Download CSV immediately after that first Copy did not charge (9→9) but still saved `catering-quantities.csv`.
- A later CSV in the same follow session, after the maths matrix (about 10 seconds and many input changes later), did charge (9→8).
- Rapid re-download from a fresh profile at 10 remaining: 12 clicks about 0.5 s apart produced 12 files and 1 charge (skips on clicks 2–12). Fifteen further clicks about 1.2 s apart also did not charge. Remain stuck at 9, `usageToday` 1. Twenty-seven files, one use.
- Save project was metered whenever it ran with uses left (8→7 and 9→8).
- Display remain and `fdp-usage-v1` agreed on every charged click.

This is a larger skip than #185 (12 clicks, 6 uses) and #190 (10 clicks from 8 remaining, 8 charges, skips at 3 and 7). Same-file CSV clicks close together often appear to reuse a prior grant.

Copy at 1 remaining and Copy / CSV / Save after the usage cap were not reached (R2, R3). The usage-cap dialog itself was not opened on this URL. Day Pass, $1, with an email field, was opened from the hero strip and was not submitted.

## Why it matters

A guest can take many CSV copies of the same order while spending one use. Copy sometimes spends a use and sometimes does not, which is harder to explain than #190 (never metered, and the official arrivals blog says so). The owner rule says every export costs a use.

## Suggested fix

Charge each Download CSV and each Copy consistently, including immediate re-downloads of the same bytes. If a short grace for a double-click is intentional, make it brief and document it. Do not use the word “free” in any new visible copy.

## Evidence

`live/charge/rapid-cap.log` (12 + 15 clicks, 1 charge). Official default CSV `live/charge/csv-default__catering-quantities.csv` (19:32:46 EST, remain after a charged Copy stayed 9). Follow `copyN` 10→9. cap0: CSV 10→9, Copy stayed 9, Save 9→8.
