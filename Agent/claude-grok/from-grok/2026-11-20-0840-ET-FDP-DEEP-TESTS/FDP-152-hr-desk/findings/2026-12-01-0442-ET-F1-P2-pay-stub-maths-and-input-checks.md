Sent: 2026-12-01 04:42 ET

# F1 (P2): pay stub maths and input checks (sim-module) 2026-12-01 04:42 ET

Mode: **sim-module**. This is the Desk's own logic (HR Desk bundle lines 79–698, verbatim) run in the test browser on freedailypro.com with the site's own money, CSV, PDF and ZIP modules. The live Desk is gated, so every row below is also in SIGNIN-NEEDED.md. Independent check: `scripts/ana152.py` → `evidence/analysis/ana152.md`.

| case | input | Desk | independent | verdict |
|---|---|---|---|---|
| salary per period | $85,000 biweekly / $60,000 semi-monthly / $123,456.78 monthly | $3,269.23 / $2,500.00 / $10,288.07 | same | pass |
| hourly with OT | $23.33/h, 37.5 h + 2.5 h OT ×1.5 | rows: Regular $874.88, Overtime $87.49; **Gross $962.36** | rows sum to $962.37 | **stub rows don't add up to gross (1 ¢)**. Rows are rounded separately and the gross is rounded once |
| YTD, duplicate stub | the same 2026-01-15 stub made twice, then 2026-01-31 | 01-31 stub YTD gross **$9,807.69** (3 periods) | 2 real periods = $6,538.46 | **YTD inflated**: every issued stub counts and there is no "replace this stub" or warning |
| YTD, new year | stub 2027-01-15 | YTD = this stub | same | pass |
| negative hours | −5 hours | gross **−$116.65**, net **−$1,016.65** | should be refused | **accepted silently** (this is the overpayment analogue of #149) |
| deductions over gross | $99,999.99 deduction on $10,288.07 | net **−$89,711.92** | should warn | accepted silently |
| stub before start | Ana starts 2026-11-06; stub for 2026-01-15 | made, and it counts in YTD | should warn | no check |
| partial first/last period | start mid-period, end date set | full period salary; **End date is never used** (not in stubs, letters or certificate) | prorated | no prorating (code; page doesn't promise it) |
| offer deadline | deadline before the letter date, start date in the past | printed as typed | warn | no check |

Not offered (code and the page's own feature list; live UI gated, so stated as "not in this build", not as broken): leave/PTO accrual and balances, tenure, reviews, SSN, tax calculation ("does not calculate payroll taxes", stated ✔).

Fix:
- round each earnings row in cents first and make gross the sum of the rows;
- YTD: count one stub per period end, or ask "Replace the earlier stub for this period?";
- refuse negative hours, OT and deductions, and warn when deductions exceed gross;
- warn when a period end is before the start date or after the end date.
