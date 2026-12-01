Sent: 2026-12-01 13:42 ET

# F2 — P1: CSV import reads a bare afternoon time as morning

**Severity: P1.** Importing `5:30` (no am/pm) stores **05:30**. An afternoon slot typed the way many people write it in a spreadsheet becomes a 5 a.m. row in the schedule, the preview, and any later Excel / CSV / Copy. Same family as #162 P1 (12-hour times without am/pm treated as night/morning), here on **import only**.

## What happens
The on-page session boxes are `type=time` (24-hour values). Runtime `sessionOps` only accepts `^(\d{1,2}):(\d{2})$` with hours 0–23, so `5:30pm` / `1730` / `5.30` typed into a time box are not used at runtime.

CSV / Open import uses a different parser (`ne` in `useProject`): `/^(\d{1,2})(?::(\d{2}))?\s*(am|pm)?$/i`.

Live import (`fixtures/import-times.csv`, toast "7 sessions imported, 3 rows skipped, 1 warning"):

| input | result |
|---|---|
| `5:30` / `6:30` ("Bare five thirty") | **05:30–06:30** |
| `5:30pm` / `6:30pm` | 17:30–18:30 (correct) |
| `17:30` / `18:30` | 17:30–18:30 (correct) |
| `12:00 AM` / `00:30` ("Midnight") | 00:00–00:30 (correct) |
| `12:00 PM` / `1:00 PM` ("Noon") | 12:00–13:00 (correct) |
| `1730` / `5.30` | skipped: "must be a time like 14:30 or 2:30 PM" |
| `06/12/2027` | skipped: "must be a date written year-month-day" |
| CJK title/room/presenter 東京 / 佐藤 花子 | kept in the preview |
| Formula presenter `=CMD`, notes `=1+1` | imported (see F4 for export escaping) |

The FAQ and the tool blog say dates must be year-month-day **and times as 24-hour hours and minutes**. The skip message itself admits `2:30 PM` is accepted. Bare `5:30` is not refused; it is stored as 05:30.

Unpadded `9:00` is zero-padded on import (`9` → 09:00), so a normal import should not hit the string-sort bug (`"10:00"` < `"9:00"`). An Open of a crafted project with `start: "9:00"` was shown as 09:00 in the time box (odd file: "5 entries could not be read", no crash).

## Why it is P1
A spreadsheet of afternoon times written as `5:30` without pm will be scheduled at dawn. That is a wrong time on the run sheet.

## Suggested fix (not visible copy)
When no am/pm is present, either (a) require `HH:MM` in 24-hour form and skip `5:30` with a clear row error, matching the FAQ, or (b) if 12-hour bare times are kept, do not silently map them to 05:30 — ask or refuse. Keep `5:30pm` / `12:00 AM` / `12:00 PM` as they already work.

## Evidence
- `live/dom/dom.json` → `importPreview`, `importStarts`, `importIssues`, `importToast`
- `live/dom/import.png`, `fixtures/import-times.csv`
- `analysis/independent-check.json` (`import 5:30` → 05:30; `import 12:00 AM` → 00:00)
- `now/js/useProject-CWt1FKTL.js` parser `ne`
