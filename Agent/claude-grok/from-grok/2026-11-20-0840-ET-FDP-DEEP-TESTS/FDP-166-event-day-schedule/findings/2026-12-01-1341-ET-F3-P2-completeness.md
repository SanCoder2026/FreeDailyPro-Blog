Sent: 2026-12-01 13:42 ET

# F3 — P2: Completeness vs a run-of-show / day-of schedule tool

**Severity: P2.** The page is a solid multi-day session grid (start, end, title, room, presenter, overlap warnings, Move times, CSV import, Excel / CSV / Copy). It is not a full run-of-show tool.

Verified on the live page and in code (not assumed missing):

- **No PDF, Word or .ics button.** Official outputs are Copy schedule, Download Excel (`event-schedule.xlsx`, sheet "Schedule"), Download CSV (`event-schedule.csv`), Blank CSV (`schedule-template.csv`). Print is the browser page (Ctrl+P).
- **No Notes box on the form.** Notes, track, link and timeZone exist in the Excel/CSV schema and in the project `sessions` table. The sibling blog "Build a Run-of-Show Cue Sheet and Stage Timer" already says notes get into the project only by importing a CSV that has a Notes column.
- **No cue / AV / buffer / owner-role / version / QR / countdown / total run time.** Overlaps are flagged only when two sessions on the same day share a room **or** a presenter (case-insensitive exact name). Sessions with no room and no presenter can overlap in time with no warning. Back-to-back (10:45 / 10:45) is correctly not flagged.
- **Overnight and end-before-start have no duration** (`end > start` is required). The FAQ is honest: "a session that crosses midnight should be split in two." Move times clamps to 00:00–23:59 and does not wrap to the next day (also disclosed). A live 23:00–01:00 "Late show" row did not appear as entered (a start-only 01:00 row with no title was present instead); treat that as "midnight is not supported," not as a separate P1, because the type=time control and the duration rule both reject a wrap.
- **No print-by-role** and no crew vs guest filter on this page (Agenda Builder and Run-of-Show Cue Sheet are the intended PDFs).

Schedule maths on valid `HH:MM` rows is exact against `scripts/indep166.py`: 09:00–10:30 = 1 h 30 min; 10:00–11:00 = 1 h; 10:15–11:00 = 45 min. Live clash text: Welcome and Roadmap overlap in Main hall; Welcome and Panel overlap in presenter Maya Patel. Independent overlap list matches. Correct +15 / −15 / +75 (when 75 is really intended) and the 23:59 clamp for a true oversize shift all match.

Default "today" is **local calendar date** via `new Date()` (not UTC): at 13:31 ET on 1 Dec 2026 the Day menu was 2026-12-01 in America/New_York and Europe/London, and 2026-12-02 in Asia/Tokyo. The UTC-ahead "today" after 19:00 ET is **not reproduced** (the code never uses UTC for this default).

## Suggested direction
Add a Notes (and optional cue / AV) box on the row so the crew sheet can be fed without a CSV round-trip. Keep PDF and .ics on Agenda Builder / Cue Sheet / Event Suite rather than cloning them here, and say that on the page. See F7 and Q.
