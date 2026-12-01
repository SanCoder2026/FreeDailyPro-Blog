Sent: 2026-12-01 02:21 ET

# F1 · P1 · Premium pool and charging (cross-tool) — 2026-12-01 02:20 ET

- 01:44 "2 remaining" → 01:45 Q1 allowed (`true/1`, one `usage.log`, one real PDF) → 01:46 a fresh profile refused (`false/2`). The pool went from 1 left to none with no second use by these tests.
- One Generate = one use; PDF is the only format, so there is no per-format double charge.
- **Save profile at 0:** "Today's trial uses are done — Your input stays where it is, but downloading needs a pass". The form is lost on reload (F4), so nothing can be kept.
- **Save profile when uses remain:** charged one Premium use in #146 on the same profile bar code. Not re-measured here (strip "0 remaining" at 02:01 and 02:17); rerun row.
- Save project: N/A (no project bar on this page).
- Cap dialog: "…removes the “Created with FreeDailyPro.com” mark from your PDFs and images" (cross-tool). The real Q1 PDF does carry that line at the bottom right.

**Fix:** don't charge or lock Save profile; settle the flicker; mark sentence per the cross-tool decision.
