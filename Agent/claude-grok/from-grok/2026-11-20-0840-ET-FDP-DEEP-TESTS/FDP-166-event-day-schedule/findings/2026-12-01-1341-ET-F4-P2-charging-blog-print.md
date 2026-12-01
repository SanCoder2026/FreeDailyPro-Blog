Sent: 2026-12-01 13:42 ET

# F4 — P2: Charging claims, cap wording, Blank/Save at 0, Ctrl+P bypass

**Severity: P2** for documentation and gating. Charging **with uses** is **UNVERIFIED-GATED** (no guest with uses appeared after 13:31 ET). Do not invent a per-click cost.

## What was verified at 0 remaining
Copy schedule, Download Excel, Download CSV, Blank CSV and Save project all opened the Professional cap dialog. No file landed. The clipboard after Copy at 0 was empty.

Two dialog bodies:

- Copy / Excel / CSV: "You've used today's trial uses" / "You've used today's 10 trial uses (shared by all Professional Tools)… Either pass removes the “Created with FreeDailyPro.com” mark from your PDFs and images."
- Blank CSV / Save project: "Today's trial uses are done" / "Your input stays where it is, but downloading needs a pass." plus the same 10-use / $4.99 / $1 / mark sentence.

This tool has **no PDF or image export**. Copy, Excel and CSV builders in `EventDaySchedule.pretty.js` do not add a "Created with" line. The mark-exemption sentence is generic pool text and does not describe these files. Badge-over-page-number is **N/A** (no tool PDF).

Blank CSV calls the ToolPage downloader `C()` with `schedule-template.csv` and **no** `{free:true}` and **no** `logUsageNow` — live, it is still locked at 0 (same pattern as #164).

Copy, Excel and CSV each call unkeyed `logUsageNow` (`b()`) before the clipboard or file. That is consistent with "Copy and downloads each count as a use," but the **count in the tool blog is wrong** (see below). Whether a second click on the same file costs another use (#162 yes, #163 no; #164 Copy charged and Excel after Copy did not; #165 Copy charged after success) needs a guest with uses (R2–R7).

Preview, Try a sample, Import CSV, Move times, Add day and the on-page clash list ran at 0 and were not charged.

**Ctrl+P at 0** printed a 3-page Letter PDF of the full page, including the preview with every session (at the time, the typo-clamped 23:59 rows), the event name, rooms and presenters. That is a limit bypass of the useful schedule, same family as #162–#165. There is no print layout (nav, trial strip, Quick Buy and project bar are included).

Save project is locked at 0. The project itself stays in this tab (`fdp-project-v1` in sessionStorage).

## Blog / FAQ vs behaviour
Tool blog `/blog/event-day-schedule`: "Copy and downloads each count as a use toward your **2 trial usages** for the day." This is a **Professional Tool** with **10** trial uses a day (strip, cap dialog, Quick Buy). The "each count as a use" part matches the code; the **2** does not.

Sibling blog `/blog/build-run-of-show-cue-sheet-and-timer`: "Programme and Show-Day Planner and Event Day Schedule are Premium Applications, with 2 trial uses a day… Agenda Builder, Run of Show Cue Sheet and Focus and Stage Timer are Professional Tools with 10 trial uses a day." Event Day-Of Schedule Builder is Professional, not Premium.

FAQ: import "times as 24-hour hours and minutes" — incomplete, because `2:30 PM` is accepted and bare `5:30` becomes 05:30 (F2). Midnight split, overlap-only-when-room-or-presenter, and "times stop at the edge of the day" are accurate. Privacy ("built and exported on your device… erased when you close the tab unless you save") matches sessionStorage and the leak check (0 marker hits in 697 requests).

## CSV / Excel fidelity (sim-module; no real trial file)
- Sim CSV: UTF-8 BOM, CRLF, formula guard on `=`, `+`, `@`, `-` (`'=HYPERLINK...`, `'+cmd`, `'@sum`, `'-1+1`).
- Sim Excel (`aoa_to_sheet`): `=HYPERLINK(...)` stored as a string cell (`t="str"`), no `<f>` formula tag. Sibling `+cmd` / `@sum` / `-1+1` also strings. Not treated as P1 on the sim file; confirm on a real download in R3.
- Filename and sheet from code: `event-schedule.xlsx` / "Schedule"; CSV `event-schedule.csv`. Event name is the first Excel row, then a header row Day, Start, End, Length, Session, Room, Presenter, Notes.

## Suggested direction
Correct the "2 trial usages" / "Premium" sentences. Decide whether Blank CSV and Save project should be available at 0. Adjust the cap sentence for tools that export spreadsheets rather than PDFs. Treat Ctrl+P as a product decision (print layout and/or count a use) — Q5.
