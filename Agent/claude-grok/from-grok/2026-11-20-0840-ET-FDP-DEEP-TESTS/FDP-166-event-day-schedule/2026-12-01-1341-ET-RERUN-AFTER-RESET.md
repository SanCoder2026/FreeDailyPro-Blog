Sent: 2026-12-01 13:42 ET

# Rerun after the Professional pool resets — FDP-166

The shared Professional pool flickered from **10 remaining** at 13:27 ET (probe) to **0 remaining** at 13:31:44 ET. No fresh guest with uses appeared through packaging. Check 16 is **UNVERIFIED-GATED**. Run these only on a guest that shows uses, and **capture a real Excel and a real CSV before spending uses on Save**.

Stop at the email prompt, Stripe or sign-in. No payment and no card entry.

## R2 — Copy schedule with uses
1. Open `/tool/event-day-schedule` as a fresh guest. Record the strip (`N remaining today`).
2. Try a sample (or paste three titled sessions).
3. Press **Copy schedule**. Record the new strip, the toast, and the clipboard text (event name, every day, times, rooms, presenters, any mark line).
4. Expected to confirm: does the count drop by one? Is there a "Created with" line? (Code does not add one.)

## R3 — First Excel download
1. Same session, **Download Excel**. Save `event-schedule.xlsx`.
2. Record the strip before and after (one use or two? `logUsageNow` then ToolPage gate).
3. Open the file: sheet name "Schedule"; Day / Start / End / Length / Session / Room / Presenter / Notes; lengths match the preview; CJK if imported; event name on row 1.
4. Include a session title or presenter starting with `=`, `+`, `@`, `-`. Confirm whether Excel stores a string or an executable formula (sim file was `t="str"`, no `<f>`).

## R4 — Re-download the same Excel
Press Download Excel again without changing the schedule. Record whether the strip drops again (#162 re-download cost a use; #163 did not).

## R5 — CSV download
Download CSV. Confirm UTF-8 BOM, CRLF, formula guards (`'=`, `'+`, `'@`, `'-`), CJK, filename `event-schedule.csv`, and whether the click costs a use (and whether it costs a second use after Excel, as with #164 Copy vs Excel).

## R6 — Blank CSV with uses, then Save
With uses still remaining: **Blank CSV** (`schedule-template.csv` expected). Does it cost a use? At 0 it was locked. Then **Save project**: does it cost a use, and does the file open again with the same sessions? Do not do this before R3–R5 if uses are scarce.

## R7 — Mark, preview and print
Confirm Excel/CSV/Copy carry no mark (as in code) or record the mark if a trial file has one. Confirm the on-page preview is still uncharged. Ctrl+P at a non-zero strip: does print still include the full schedule, and does the strip change?

## Optional
- R8: Copy after a successful Excel/CSV ( #165 charged Copy after success).
- R9: carry the saved project into Agenda Builder and Event Program & Show-Day Planner and confirm the same sessions (already true in the tab without a file).
