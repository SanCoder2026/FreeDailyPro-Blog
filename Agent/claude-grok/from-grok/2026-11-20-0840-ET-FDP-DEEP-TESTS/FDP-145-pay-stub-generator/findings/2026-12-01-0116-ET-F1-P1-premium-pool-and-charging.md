Sent: 2026-12-01 01:17 ET

# F1 · P1 · Premium pool and charging (cross-tool) — 2026-12-01 01:16 ET

- **Save profile is locked at 0 Premium uses.** The crafted profile was loaded and Save profile pressed → "Today's trial uses are done. Your input stays where it is, but downloading needs a pass…" No file (live/profile/profile.json).
- **PDF and Word each cost a use.** R1: PDF → `usage.log`, `true/1`; Word → `usage.log`, `false/2`. Getting one stub in both formats spends the whole day's Premium trial. The blog says "The download counts as one use; the preview does not", which reads as one use per stub.
- **The pool flickers.** Fresh profiles minutes apart were allowed (00:47, 00:56), refused (00:48–01:04) and "2 remaining" (side at ~01:02, 2 of 6 matrix geo profiles).
- The cap dialog says either pass "also unlocks every Professional Tool and removes the 'Created with FreeDailyPro.com' mark from your PDFs and images". The trial PDF does carry the badge line; the Word file does not.
- Preview is not charged (confirmed: no usage call on Preview).

**Fix:** allow Save profile at any count. Count PDF + Word of the same stub as one use, or label the buttons "uses 1 trial use each". Settle the dialog sentence per the cross-tool decision.
