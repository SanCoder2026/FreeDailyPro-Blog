Sent: 2026-12-01 15:15 ET

# F2 (P2) — Completeness: no on-page cue table, no typed notes, no overnight length

## Intent
A crew cue sheet should let the user review every cue, attach notes, and handle a show that crosses midnight, without a spreadsheet detour.

## What is strong
Landscape PDF with Time, Dur, Item, Who, Where, Cue / notes, and a Done tick box. Overlaps in red ("overlaps the one above"), long gaps as "gap of …" lines, "ends before it starts" in red. Header and column titles repeat when a new day or page starts. Sample and project sessions work. Independent maths for the sample (6 items, 6 h 15 min, 0 overlaps, 2 long gaps) and the rich project (10 items, 7 h 15 min, 1 overlap, 3 long gaps, 1 ends-before) matched the tiles and the official PDFs.

## Gaps vs a stage-manager sheet
- **No on-page preview** of parsed rows — only Items / Overlaps / Long gaps tiles and the ends-before sentence. Parsed times are invisible until the PDF.
- **Typed source has no Notes field.** Cue text comes only from `session.notes` in the project. The official guide says Event Day Schedule has no Notes box, so notes arrive by CSV import on that sibling and then this page prints them. Confirmed: rich-project notes appeared in the official PDF; typed lines cannot carry cues.
- **Typed programme is not written into the project.** Reload clears the textarea, title (back to "Run of show") and gap threshold (back to 60). Save project therefore cannot keep a typed-only programme.
- **Midnight is treated as "ends before it starts."** `23:00–01:00` is printed with no duration and a "Fix the time" alert. Duration is only `end - start` when end is later the same clock day (`sessionOps` `M`). The `timeZone` field on sessions is ignored.
- No cue numbers, standby/go, role tabs, print-per-role, countdown, or revision stamp (the Title box is the only heading; default "Run of show"). No CSV, Excel, Word, or Copy. Filename is always `run-of-show.pdf`.
- Overlap here is any negative gap on a single timeline (not the sibling's room/presenter clash). That is the right rule for a crew sheet of one show, and the guide already warns that the schedule clash check is narrower.

## Suggested change
Add a parsed table (with notes) above the download button; write typed lines into project sessions when the user wants; compute overnight length when end < start (or a "next day" tick) instead of only warning; add a Notes field on the schedule sibling or on this typable source.
