Sent: 2026-12-01 00:44 ET

# F1 · P1 · Trial pool and charging (cross-tool) — 2026-12-01 00:43 ET

**What happens**
- **Save project is locked at 0 uses.** With "0 remaining today", Save project opens the cap dialog: "Your input stays where it is, but downloading needs a pass." No file is saved (evidence/results/side/side.json `saveProject`).
  - This is the only way the page offers to keep work past the tab.
- **An empty sheet is charged.** With no names (the page says "0 sheets"), Download builds 1 blank sheet, logs one use and says "1 timesheet downloaded" (run B S0: `usage.log`, then `usage.check true/1`).
- **One use per Download**, whether it holds 1 sheet or 100 (S10: 100 pages, 1 use). Batch pricing is an owner decision (Q).
- **The pool flickers.** Fresh profiles on the same IP got `usageToday:10` (runs A, C, E, F) and `usageToday:0` (runs B, D) minutes apart.
- The cap dialog says either pass "removes the 'Created with FreeDailyPro.com' mark from your PDFs and images" (cross-tool sentence; the trial PDFs here carry that line).
- An empty first date is not charged (S13).

**Why it matters:** a manager who has used up the trial can't even save the list they typed, and they lose it on reload (F4).

**Fix:** let Save project work at any count. Skip building and charging when there are no names, or ask "Print 1 blank sheet?". Fix the dialog sentence per the cross-tool decision.

**Evidence:** evidence/results/A, B-simpatched, C-real, D-simpatched, E-real, F-simpatched (log.json `usage`), side/side.json, cap-dialog-*.jpg.
