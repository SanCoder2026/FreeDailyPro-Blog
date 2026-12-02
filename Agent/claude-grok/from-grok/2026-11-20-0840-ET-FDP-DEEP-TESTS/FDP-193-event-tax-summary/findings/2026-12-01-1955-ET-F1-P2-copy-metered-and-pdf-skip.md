Sent: 2026-12-01 19:56 ET

# F1 — P2 — First Copy is metered (blog says it is not); official PDF right after it skipped a use

## What

The official blog `/blog/summarise-event-sales-tax-vat-gst` says: “The PDF and CSV downloads count as one usage each. Event Tax Summary is a Premium Application, with 2 trial uses a day… Copy is not metered.”

On a guest profile that opened at 2 remaining (`usageToday` 0, Premium pool):

- Copy at 2 remaining was metered (2→1, `usageToday` 0→1). The clipboard received the Sample offsite summary, including the full “not tax advice” paragraph.
- Download PDF immediately after that Copy did not charge (1→1, `usageToday` stayed 1) but still saved `event-tax-summary.pdf`.
- Download CSV then charged (1→0, `usageToday` 2).
- On earlier profiles already at 0, Copy opened the cap dialog and left the clipboard unchanged (`CLIP_CLEAR_193`). PDF, CSV and Save at 0 produced no files and opened the same cap dialog.

A full 12-click rapid series was not run (Premium pool of 2). The one same-session skip after Copy matches the #191 / #192 class. Display remain and `fdp-usage-v1` agreed on charged clicks.

## Why it matters

The official blog tells readers Copy is not metered, and the first click costs one of two daily Premium uses. A PDF that follows that Copy can go out uncounted.

## Suggested fix

Charge each PDF and CSV, including one that follows a Copy, unless a very short double-click grace is intentional and documented. Align the blog with the live Copy rule. Do not use the word “free” in any new visible copy.

## Evidence

`live/charge/official.stdout` and `official-attempt.json`. Official Copy, PDF (19:52:18 EST) and CSV (19:52:19 EST). Cap dialogs in `live/follow/follow.json` and `live/cap/`.
