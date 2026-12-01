Sent: 2026-12-01 15:15 ET

# F6 — Cross-tool findings (reproduced / not / N/A)

| Item | Result | Notes |
|---|---|---|
| Time misreads (#162 afternoon-as-night; #166 bare 5:30 and Move-times 4.200) | **Reproduced** (bare 5:30) | Official PDF printed `5:30-6:00` as 05:30–06:00 (F1). `5:30pm`, `5pm-6pm`, `2-3 PM`, `12:00 AM/PM`, 24-hour, and `09.00` dots worked. `1730` skipped. End-before-start and midnight crossing flagged, duration omitted (F2). No Move-times control here; gap typo `4.200` changes the threshold, not the times (F5). Project `HH:MM` is not re-parsed. |
| European / odd number boxes | **Not reproduced as P1 inflation** | Only the gap box. `49,99`/`1,5` fall back to 60; `4.200`→5; `1e9`→600 (F5). |
| Date misreads / UTC today-ahead | **Not reproduced** | Day is `type=date`; default was local today. PDF dates use UTC noon of the ISO day and were correct. |
| CSV import quirks | **N/A** | No CSV import or export on this page. Typed lines + Open project only. |
| Non-Latin dropped or as images | **Reproduced** | CJK and Arabic are images in the official PDF, missing from the text layer (F3). |
| Long text / many rows | **Mostly OK** | Long notes wrap. 80 typed lines: 32 valid 30-min items, 48 skipped (hour ≥ 24), no crash. |
| Word `nodebuffer` | **N/A** | No Word button. |
| Form lost on reload / crash on odd data | **Reproduced for typed** | Typed programme, title and gap threshold clear on reload. Project sessions persist (F2). No crash on the rich file or typo values. |
| Cap dialog sentence; trial mark | **Mark yes; cap UNVERIFIED** | Official trial PDF has "Created with FreeDailyPro.com". Cap not reached (RERUN R1). Sign-in exemption UNVERIFIED (R2). |
| Mark covers page number / footer / last row | **Reproduced** | Pill covers `1 / 2` and `1 / 1` (F3). Last row not covered. |
| Limit bypass via Ctrl+P or preview | **Partial** | No PDF preview. Ctrl+P prints the form unmarked, not the landscape cue sheet (F3). |
| My event bar / pass-key / carry / Save cost / write charged | **See F4, F7** | Bar and pass-key warning present. Reads `#166` / project sessions correctly; carry to Event Day Schedule and Agenda Builder confirmed (10 sessions, names on the schedule). Typed lines are not written back. **Save project costs 1 use.** No other write button. |
| Sample buttons | **Reproduced (good)** | "Try a sample" loads "Sample offsite", 6 items, 6 h 15 min, 0 overlaps, 2 long gaps, uncharged. |
| Mobile overflow, `/ar` 404, English locale pages | **Reproduced** | `/ar` 404; H1 and chrome stay English (F5). Overflow px in matrix results. |
| Per-file / per-click charging | **Reproduced** | PDF 1, re-PDF 1, Save 1. Empty download and sample uncharged. No Copy/CSV. |
| Header or footer collisions | **Reproduced** | Mark vs page number (F3). |
| Wrong blog/FAQ Premium, 2 uses, Copy free, 404 slugs | **Reproduced in part** | Official guide wrongly calls Event Day Schedule Premium / 2 uses. This tool's own tier in that guide is correct (Professional, 10, PDF counts). Related YouTube uses the old slug and "two trial uses." `/blog/run-of-show-cue-sheet` 404, not linked. FAQ is accurate. No "Copy not metered" line here (no Copy). |
