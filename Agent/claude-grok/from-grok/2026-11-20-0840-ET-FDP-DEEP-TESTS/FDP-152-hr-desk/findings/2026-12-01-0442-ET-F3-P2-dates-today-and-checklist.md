Sent: 2026-12-01 04:42 ET

# F3 (P2): "today" in UTC and the I-9 business-day dates (sim-module) 2026-12-01 04:42 ET

- **"Today" is the UTC date** (reproduced from #149). With the test clock at 2026-12-01 19:30 ET, the Desk's today is **2026-12-02**. This drives the offer-letter date, the pay stub period-end default, the week-of default and the issued-log date. Every evening after 19:00 ET (20:00 in summer), US employers get tomorrow's date on letters and the log.
- **I-9 Section 2:** the checklist says "Within 3 business days" but adds 3 **calendar** days:

| start | Desk due | 3 business days | note |
|---|---|---|---|
| Fri 2026-11-06 | Mon 11-09 | Wed 11-11 | early by 2 days |
| Sat 2026-01-31 | Tue 02-03 | Wed 02-04 | start on a Saturday isn't flagged |
| Thu 2026-12-31 | **Sun 2027-01-03** | Tue 01-05 (Wed 01-06 counting New Year's Day) | due date on a Sunday |
| Tue 2028-02-29 | Fri 03-03 | Fri 03-03 | pass |

  An early date is the safe side of the rule, but a due date that contradicts the label (and lands on a weekend) undermines trust in the checklist. The handbook and week-1 items (+5) also land on weekends.
- Passes: day-30 check-in (incl. 2028-02-29 + 30 = 2028-03-30), Monday-start timesheet weeks for a Sunday, a leap week and both DST weeks, salary periods at month ends.

Fix: use the local date (as Expense Tracker #151 does), and count business days for "business day" items.
