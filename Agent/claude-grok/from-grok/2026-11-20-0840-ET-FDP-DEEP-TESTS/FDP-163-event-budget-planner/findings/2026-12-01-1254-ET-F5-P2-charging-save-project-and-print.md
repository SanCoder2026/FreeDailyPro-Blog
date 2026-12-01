Sent: 2026-12-01 12:55 ET

# F5 · P2 · Charging (verified on real files), Save project charged and locked at 0, and the full budget printable at 0 · 2026-12-01 12:54 ET

**Real (verified 12:40:18–12:40:42 ET, one guest, 10 → 6):**
- Download Excel → 9.
- **The same Excel again → 9 (not charged; byte-identical file).**
- Download CSV → 8.
- **The same CSV again → 8 (not charged).**
- Add an expense, Excel → 7.
- Blank CSV → 7 (not charged).
- **Save project → 6** (`My-event.fdp-project.json`, the user's own project file).
- One `usage.log` per charged file. The gate is keyed to the file, so the #162 per-click charge does not happen here; Excel and CSV of the same budget each cost a use (per format, by design).

**At 0 uses (verified, real page, 12:37 ET):**
- Download Excel and Download budget and expenses CSV each make one `usage.check` and open: "Today's trial uses are done · Your input stays where it is, but downloading needs a pass. You've used today's 10 trial uses (shared by all Professional Tools)… Either pass removes the “Created with FreeDailyPro.com” mark from your PDFs and images." No file.
- **Save project** (2 checks) opens the same dialog, so at 0 uses the user cannot keep the budget past the tab (the project is erased when the tab closes). Same as #162; Q3.
- Blank CSV downloads at 0 without a use (marked as not charged in code), which is right.

**Ctrl+P at 0:** the page prints in 4 pages with the tiles, every category row (planned, spent, left) and the latest 20 expenses (`live/dom/ctrlp-print.pdf`). That is the whole budget without a use. For a calculator this is expected (the result is on screen), but there is no print layout: ads, menus and the form print too (Q4).

**Mark:**
- Excel and CSV are not stamped. The stamp applies to PDFs and images only, and no “Created with FreeDailyPro.com” text is in the real files. So the mark-over-totals check is N/A.
- The cap dialog's "removes the mark from your PDFs and images" has nothing to remove on this tool (Q5).
