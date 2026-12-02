Sent: 2026-12-01 19:47 ET

# F1 — P2 — First Copy is metered (blog says it is not); rapid CSV re-download skips almost every click

## What

The official blog `/blog/export-dietary-and-access-summary` says: “The PDF and CSV downloads count as one usage each. The tool is a Professional Tool, with 10 trial uses a day… Copy is not metered.”

On this tool, live:

- The first Copy text at 10 remaining was metered (10→9, `usageToday` 0→1). The clipboard received the counts-only Sample offsite text, including the named access line.
- Later Copy clicks at 9 remaining (rapid-cap session) were not metered. The list still copied.
- Download PDF immediately after that first Copy did not charge (9→9) but still saved `dietary-and-access-summary.pdf`.
- Download CSV with the names box off charged (9→8). With the names box on, a second CSV of the same bytes did not charge (7→7).
- Later PDFs (names-on, edge cases) and the edge CSV each cost one use. Save project cost one use (5→4 and 9→8).
- Rapid re-download of the sample CSV from a fresh profile at 10 remaining: 12 clicks about 0.5 s apart produced 12 files and 1 charge (skips on clicks 2–12). Fifteen further clicks about 1.6 s apart also did not charge. Remain stuck at 9, `usageToday` 1. Twenty-seven files, one use. Same pattern as #191.

Display remain and `fdp-usage-v1` agreed on every charged click. The usage-cap dialog at 0 was not opened, because same-file CSV clicks would not drain the pool (R2). Day Pass, $1, with an email field, was opened from the hero strip and was not submitted.

## Why it matters

The official blog tells readers Copy is not metered, and the first click costs a use. A guest can also take many CSV copies of the same sheet while spending one use.

## Suggested fix

Charge each Download PDF, Download CSV and, if the owner rule stands, each Copy, including immediate re-downloads of the same bytes. Align the blog with the live rule. If a short grace for a double-click is intentional, make it brief and document it. Do not use the word “free” in any new visible copy.

## Evidence

`live/follow/follow.log` (Copy 10→9, PDF skip, CSV 9→8, names CSV skip). `live/charge/rapid-cap.log` (12 + 15 clicks, 1 charge). Official sample PDF 19:42:42 EST, CSV 19:42:43 EST.
