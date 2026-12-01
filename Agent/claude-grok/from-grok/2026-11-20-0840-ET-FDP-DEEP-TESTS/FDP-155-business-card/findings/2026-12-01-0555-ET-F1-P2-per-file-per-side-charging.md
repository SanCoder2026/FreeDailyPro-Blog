Sent: 2026-12-01 05:56 ET

# F1 (P2): every file and every side costs a Premium use · 2026-12-01 05:55 ET

**Real (05:46 ET, fresh guest with 2 uses):**

| click | file | strip | usage.log |
|---|---|---|---|
| Print-ready PDF | business-card-print-mkr-4455-株式会社-studio.pdf | 2 → 1 | 1 |
| Front as PNG | business-card-front-mkr-4455-株式会社-studio.png | 1 → 0 | 1 |
| Print-ready PDF again | cap dialog | 0 | 0 |

One log per click, so no double counting. **Code:** both buttons call `logUsageNow()` before building; the PNG button saves only the side on screen, so the back PNG is a third use (RERUN R1).

**Effect:** with 2 Premium uses a day, a guest who wants the print PDF and the two PNG sides (for a web profile, an email or a proof) can't get them in one day; a typo fix after a download costs another use.

**Fix (owner decision, Q1):** count one use per card design per day, or make the PNG of a design already exported as PDF part of the same use.
