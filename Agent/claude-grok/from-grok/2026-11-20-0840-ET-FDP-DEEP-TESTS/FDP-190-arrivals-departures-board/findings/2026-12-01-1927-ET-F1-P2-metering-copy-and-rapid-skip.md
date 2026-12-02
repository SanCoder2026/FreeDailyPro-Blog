Sent: 2026-12-01 19:27 ET

# F1 P2 — Copy is never metered (including at 0); rapid re-download skips uses

## Copy

With 8 uses remaining, Copy wrote the board to the clipboard (“Copied”) and left remain at 8, `usageToday` at 2. After the typo-cap profile reached 0, Copy again wrote the board (truncated flight strings included) and remain stayed 0; no cap dialog. Save project, by contrast, was metered with uses remaining (8→7 in the typo session; 9→8 in the follow session) and blocked at 0 by the cap dialog.

The official blog says “copying is not metered.” Live behaviour matches the blog and does not match the owner rule that copy, save, print and download each spend a use. A guest at 0 can still hand a driver the board as copied text.

## Rapid re-download

Starting at remain 8, ten clicks of the same official-style PDF produced ten files and eight charges. Clicks 3 and 7 saved a file and did not decrement remain (`usageToday` delta 0). `usage.log` was posted 10 times in that first charge session: 1 official PDF + 1 official CSV + 8 rapid charges (the two skipped PDFs and the uncharged Copy did not post). File text matched the official sample; only pdf-lib timestamps differed (2,673–2,675 B).

When later drain clicks were spaced about one second apart, every click charged. The skip is real and looks timing-related, the same class as #185 (12 clicks, 6 uses) and the possible #188 3-action / 2-use pattern.

## Suggested direction

Charge Copy the same way as CSV and PDF if that is still the owner rule, including at 0 remaining, and close the rapid-click hole so each downloaded file spends one use. If Copy is meant to stay uncharged, say so in the on-page FAQ (the blog already says it; the pack FAQ on #189 and the owner policy do not).
