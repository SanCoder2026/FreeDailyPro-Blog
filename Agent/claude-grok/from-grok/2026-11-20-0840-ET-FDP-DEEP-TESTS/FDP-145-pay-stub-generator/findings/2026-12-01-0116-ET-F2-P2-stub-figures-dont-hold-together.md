Sent: 2026-12-01 01:17 ET

# F2 · P2 · Stub figures that don't hold together — 2026-12-01 01:16 ET

Independent check: scripts/ana145.py → evidence/analysis/calc-check.json. The sums are right; the problem is what the tool lets through and how it prints it.

| case | what is printed | issue |
|---|---|---|
| S3 | Gross $100.00 … Total deductions -$557.65 … **Net pay: $-457.65** | deductions over gross, no warning |
| S4 | federal 100% + state 100% → **Net pay: $-861.20** | each % ≤ 100 is checked, the total is not |
| S14 | pre-tax retirement $5,000 on $1,000 → **Net pay: $-4,076.50** | – |
| R1 | "Regular pay (80 h at $23.46): $1,876.48" | 80 × 23.46 = 1,876.80; pay uses the typed 23.456 |
| R1 | "Overtime (6.5 h): $228.70" | no rate or multiplier shown, so the reader can't check it |
| S16 | pay date 2026-11-01 for period 2026-11-16…29 | accepted |
| S5 | gross $0.00, "No deductions", net $0.00 | accepted |
| default | period start = end = today | one-day period by default |
| S7 | OT hours "1.500" → 1.5 h | a European "1.500" (= 1500) is read silently as 1.5; "1.234,56" is read correctly |

Correct (✓): 16/16 built cases match on gross, every deduction, total deductions, net and year-to-date. The blog's three worked examples match too.

**Fix:** a blocking message or confirmation when deductions exceed gross; print the rate as used; show "6.5 h × $23.46 × 1.5"; warn on a pay date before the period and on $0 gross; default to the last two weeks; ask "1.500: did you mean 1,500?".
