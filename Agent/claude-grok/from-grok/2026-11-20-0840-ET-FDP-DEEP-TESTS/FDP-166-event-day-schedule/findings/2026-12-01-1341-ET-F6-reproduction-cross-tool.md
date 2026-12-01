Sent: 2026-12-01 13:42 ET

# F6 — Cross-tool findings (reproduced / not reproduced / N/A)

Checked against the standing list from #162–#165 on Event Day-Of Schedule Builder (live + code + sim-module). Times below are America/New_York.

| item | result | notes |
|---|---|---|
| Time misreads (#162 P1: afternoon printed as night; 12-hour vs 24-hour; 12:00 AM/PM; 1730; 5.30; 5:30pm; durations min vs h; overlaps; midnight; end before start; DST) | **Reproduced (import and typo).** Not reproduced on the live `type=time` boxes for a normal picker entry. | Import `5:30` → 05:30 (**F2**, P1). `5:30pm` / `12:00 AM` / `12:00 PM` / `17:30` import correctly. `1730` and `5.30` skipped. Duration only when `end > start` (no overnight length). Overlaps only with room or presenter — matches FAQ. Move typo **F1**. Default today is local, not UTC. DST is N/A (naive clock times, no zone conversion; FAQ says so). Unpadded `9:00` would sort after `10:00` as strings; import zero-pads. |
| European / odd numbers in duration or count boxes (`4.200`, `7.5`, `1e9`, `1,5`, negatives, 0) | **Reproduced** on Move times (**F1**) | Same strip as #164 Move dates. `0` and `abc` refused. `-15` works when typed correctly. |
| Date misreads (MM/DD vs DD/MM, impossible dates, UTC "today" a day ahead after 19:00 ET) | **Not reproduced** for UTC-ahead today. Slash dates refused. | Default day = local `new Date()` (NY 2026-12-01, Tokyo 2026-12-02, London 2026-12-01 at 13:31 ET). Import `06/12/2027` skipped. Odd project `2026-13-40` skipped. Add-day uses `type=date`. |
| Non-Latin text as images or dropped in output and file names | **Not reproduced** on preview / import (no tool PDF). | 東京 / 佐藤 花子 visible in the import preview and after odd Open. Official file names are fixed (`event-schedule.xlsx` / `.csv`). Real Excel/CSV glyphs UNVERIFIED-GATED. |
| Long text and many rows (pagination, split rows) | **N/A / limited** | No official paginated PDF. Many-row Excel/print not run with uses. |
| Word export `nodebuffer` error (#158) | **N/A** | No Word button. |
| Form lost on reload; crash on odd saved data | **Not reproduced** as a crash or a full form loss | Tab reload kept the event name and sessions. New tab is empty (disclosed). Odd Open: 5 entries skipped, no crash. An empty added day dropped (F5). |
| Cap dialog sentence; trial output mark; sign-in-name exemption | **Partial** | Cap names 10 Professional uses, $4.99, $1, and a mark on **PDFs and images**. This tool has no PDF/image export; Excel/CSV/Copy have no mark in code. Exemption not applicable. Real trial file UNVERIFIED-GATED. |
| Mark badge covering page number / footer / last row | **N/A** | No tool PDF. |
| Limit bypass via Ctrl+P or the preview | **Reproduced** | Ctrl+P at 0 printed the full preview (3 pages). Preview itself is uncharged. |
| "My event" project bar and guest-pass key warning; carry between Event tools; same data as Event Program & Show-Day Planner and Agenda Builder #162; Save cost; locked at 0 | **Reproduced** | Sample bar: "Project: Sample offsite…", pass-key warning present. After naming "Zelda Harbor Partner Day MKR-166A", the same project bar and `hasSchedule: true` appeared on Agenda Builder, Event Program & Show-Day Planner, Run-of-Show Cue Sheet and Event Checklist Planner. Save project locked at 0. Whether Save costs a use when uses remain is UNVERIFIED-GATED. |
| Sample buttons | **Reproduced (works)** | Try a sample → Sample offsite, Fri 13–Sat 14 Nov 2026, sessions including 09:00–09:30 Welcome (Main hall, Maya Patel) through 19:00 Team dinner (no end). No clash on the first-day preview shown. |
| Mobile overflow, /ar 404, English-only locale pages | **Reproduced** | iPhone SE 329/320; 320/360 button + YouTube iframe; /ar 404; English H1 and form on locale pages (F5). |
| Per-file / per-format / per-click charging; double count; Test page or preview charged | **UNVERIFIED-GATED** with uses | At 0, Copy, Excel, CSV, Blank and Save are locked. Preview / sample / import uncharged. Re-download vs first click needs R2–R7. |
| Header or footer collisions | **N/A** | No tool PDF. Ctrl+P is the web page (strip, nav, preview). |
| Wrong blog or FAQ sentences about charging, formats or contents | **Reproduced** | Tool blog: "2 trial usages." Sibling cue-sheet blog: this tool is a "Premium Application" with 2 uses. FAQ "times as 24-hour" is incomplete (F2, F4). |

#162 Agenda Builder is a **different output** (programme PDF) on the **same project sessions**. Event Program & Show-Day Planner exposes the same schedule actions (Add session, Copy, Excel, CSV, Import, Blank, Save) as this page. See F7.
