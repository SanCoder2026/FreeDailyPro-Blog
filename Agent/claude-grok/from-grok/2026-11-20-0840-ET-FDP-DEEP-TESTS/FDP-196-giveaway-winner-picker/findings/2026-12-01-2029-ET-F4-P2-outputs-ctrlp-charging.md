Sent: 2026-12-01 20:30 ET

# F4 — P2 outputs, charging, cap wording, Ctrl+P

## Official files agree

First live draw (20:21:26 America/New_York): Winner 1 Ana, Winner 2 Ann, Backup 1 `=1+2`, Backup 2 🎉 Prize. Copy text, the on-screen record and `giveaway-draw.csv` name the same people in the same order. SHA-256 `6c831d302aedb6c63b320744eee20c0733140e9f52b57b1e5bd8f2d29ece5e30` independently matches `name + TAB + tickets` over the 10-entry, 13-ticket list. CJK and Arabic names appeared in the second official CSV. Formula cells are prefixed with `'`. UTF-8 BOM and CRLF. There is no official PDF or PNG (so Helvetica / WinAnsi glyph drop is N-A here).

## Date column is UTC

CSV `Date` is `result.when = new Date().toISOString().slice(0, 10)`. On this evening run every official row is **2026-12-02**, while the record line is `Drawn at: 2026-12-01 20:21:26 America/New_York (2026-12-02T01:21:26.212Z)`. The local + UTC line is honest; the Date column looks like tomorrow.

## Charging (live)

| Action | Uses |
|---|---|
| Sample, typo edits, Use my guest list, reading the result | 0 |
| Draw (first) | 1 (`usage.log` at 20:21:26) |
| Copy at 9 remaining | 0 (toast “Copied.”) |
| Download record, including 12 rapid re-clicks of the same file | 0 (not a metered-download skip; the download is unmetered while uses remain) |
| Draw again | 1 (`usage.log` at 20:21:48; a too-early poll first showed delta 0) |
| Save project | 1 |
| Copy at 0 remaining | still copies (“Copied.”), no cap dialog |
| Download record at 0 | cap, no file |
| Save project at 0 | cap, no file |
| Draw again at 0 | **new result, no cap dialog** |

At 0 remaining, Draw again produced Draw number 2, Winner 1: Ed, Backup 1: Ana, discarded the 20:25:36 draw, timestamp 20:25:51 America/New_York, remain still 0. The leftover toast was “downloading was not done,” from the earlier Download cap. Ctrl+P then printed that new result.

## Cap wording

Prices $1 and $4.99, 10 Professional uses, midnight UTC, Not now, Workflow products not included — all correct. The dialog still says a pass “removes the ‘Created with FreeDailyPro.com’ mark from your PDFs and images.” This tool’s official file is a CSV. The sentence appeared on Download and on Save.

## Ctrl+P at 0

Chromium Letter PDF, 2 pages, 268,724 bytes, created 20:26:00 EST, title set, footer URL chrome, **no** “Created with FreeDailyPro.com” pill. It includes Winner 1: Ed, the draw-2 record, and the leftover “trial uses are used up” toast. Same class of unmarked print as #185–#195.
