Sent: 2026-12-01 13:10 ET

# F1 · P1 · "Move dates" misreads the day count and writes the wrong due date on every task · 2026-12-01 13:08 ET

**Verified on the real page** (`live/dom/dom.json`, move battery). The site's number handling is: strip every character except digits and minus, then `Math.round(Number(…))`. Those new due dates are what Excel, CSV and a print-out will show.

| typed | box becomes | days actually moved | a person meant |
|---|---|---|---|
| `7.5` | 75 | **75** | 8, or refuse a fraction |
| `1,5` | 15 | **15** | 1.5 or 15 (EU) — at least ask |
| `1e9` | 19 | **19** | refuse |
| `4.200` | 4200 | **4,200** (due dates jump to 2038) | 4.2, or 4,200 if they really meant thousands |
| `10-20` | 10-20 | not moved (`Number` is not a value) | refuse a range |
| `-14` | -14 | **−14** (correct) | |
| `7` / `3` | 7 / 3 | exact (correct) | |
| `abc` / `0` | empty / 0 | refused: "Enter the days to move, such as 7 or -14." (correct) | |

After `4.200`, a Wedding list that ran from mid-2026 to June 2027 was dated **March–May 2038**. Those dates stay in the project and would be in any later download.

**What is right elsewhere:** the Event date is a date picker (no typed MM/DD vs DD/MM). Template due dates and "today" / overdue / due-soon flags all match an independent calendar check (`analysis/independent-check.json`, real page: Wedding 2027-06-12, Birthday 0.5-week = 4 days, leap-day 2028-02-29, a past Fundraiser). CSV import refuses `06/12/2027`, `12/06/2027` and 29 Feb 2027, leaving the due date blank with a warning — it does not invent a date.

**Why P1:** a typo or a European decimal in "Move dates" rewrites every due date. A printed or shared checklist with 2038 dates (or a 75-day shift when 7.5 was typed) sends the team to the wrong week.

**Fix (Intent / Outcome):**
- accept only a whole number of days (optionally with a leading minus);
- refuse `7.5`, `1e9`, `4.200`, ranges, and thousand-grouped figures with a message next to the box;
- show "Move every date by 7 days, to 19 Feb 2027?" before applying.
