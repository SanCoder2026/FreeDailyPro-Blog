Sent: 2026-12-01 00:44 ET

# F2 · P2 · Calculation errors in a pay record — 2026-12-01 00:43 ET

Independent check: scripts/ana144.py → evidence/analysis/calc-check.json (exact minutes; real elapsed time in America/New_York).

| | case | tool (preview = PDF) | correct | note |
|---|---|---|---|---|
| a | S5 07:00–07:00 ×5 | 0.00 h over 0 days; PDF prints the times with blank hours, "Total hours: ______" | 24 h/day (120 h) or a warning | `je()`: start == end → null, no message |
| b | S6 22:00–06:00 daily, week of 8 Mar 2027 | 56.00 h, $1,120.00 | 55 h, $1,100 (13→14 Mar has 7 h) | clock maths only; FAQ/blog say "22:00 to 06:00 is 8 hours" |
| c | S1 rate 23.456 | rate printed $23.46; Pay $879.60 | either $23.456 printed or pay 37.50 × 23.46 = $879.75 | the printed sheet doesn't add up |
| d | S3 09:00–17:07 ×5, $25 | 40.60 h, $1,015.00 | 40.58 h, $1,014.58 | each day rounded to 2 dp, then summed |
| d | S12 00:01–23:59 ×7 | 167.79 h | 167.77 h | same |
| e | S12 break -30 | PDF Break column "-30"; hours as if 0 | 0 (or refuse) | the printed row contradicts its hours |
| f | S12b rate -5 | pay line silently dropped | warning | – |
| g | S4 break = shift | preview "0.00 hours over 0 days" + warning; PDF "______" | consistent wording | preview ≠ PDF wording |

Correct (✓): S2 overnight with break 7.25 h × 14 = 101.50, $1,827.00; S7 Feb 2028 = 29 rows, 21 weekdays, 168 h; S9 31 × 7 = 217 h, $3,363.50; S9a 147 h; P1–P4 totals; S6b (no DST night inside the week).

**Fix:** treat start = end as 24 h (or show the break warning style). Work out elapsed time in the project's time zone (the project already has `timeZone`), or print "times are clock times; DST nights differ". Round the rate before multiplying, or print it as typed. Sum minutes and round once. Clamp the break before printing. Warn on a negative rate.
