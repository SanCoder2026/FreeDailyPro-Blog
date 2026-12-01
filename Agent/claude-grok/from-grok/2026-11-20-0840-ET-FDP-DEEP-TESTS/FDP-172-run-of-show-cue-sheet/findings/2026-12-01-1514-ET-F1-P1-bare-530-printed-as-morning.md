Sent: 2026-12-01 15:15 ET

# F1 (P1) — Bare `5:30` is printed as 05:30 on the official cue sheet

## Intent
A stage manager who types a familiar 12-hour time without am/pm should not get a morning time on the sheet they hand the crew.

## Why it matters
A wrong time on a printed cue sheet is a show-day failure. The page has no parsed preview of start/end, so the mistake is only visible after a trial use is spent on the PDF.

## What we saw (real official PDF, 15:08 ET, `live/dom/run-of-show-times.pdf`)
Typed line `5:30-6:00 Bare five thirty | Jordan Lee | Room B` was printed as **05:30–06:00**. The same PDF printed `5:30pm-6:00pm` as 17:30–18:00, `5pm-6pm` as 17:00–18:00, `2-3 PM` as 14:00–15:00, `12:00 AM-12:30 AM` as 00:00–00:30, and `17:30-18:00` as 17:30–18:00. `1730 No separator lunch` was skipped (the skip banner names the line). Dot times `09.00-09.20` worked.

This is the same bare-`5:30` → 05:30 behaviour reported on Event Day Schedule (#166) CSV import. The cue sheet's typed parser (`programmePdf` `re` / `T`) uses 24-hour `N(hour, minute)` when no am/pm is present, so 5:30 becomes 05:30. Project sessions already stored as `HH:MM` are not re-parsed; a wrong time in the programme grid would be printed as stored.

## Suggested change
- Show a parsed cue table (start, end, duration, title) on the page before download, in 24-hour and a 12-hour hint.
- If a start hour is 1–11 with no am/pm, ask or show "05:30 (morning). Add pm if you mean evening."
- Do not change `5:30pm` or 24-hour entry, which already work.
