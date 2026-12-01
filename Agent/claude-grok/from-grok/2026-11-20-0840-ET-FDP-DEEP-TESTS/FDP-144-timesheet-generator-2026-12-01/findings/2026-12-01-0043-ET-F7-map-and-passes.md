Sent: 2026-12-01 00:44 ET

# F7 · Map and passes — 2026-12-01 00:43 ET

**Map:**
- Bundle TimesheetGenerator-B9bUPvNT, plus useProject (sessionStorage project), ProjectBar and pdf-lib Helvetica.
- Hours: `(end − start, +1440 if end < start) − break`, rounded to 2 dp per day; total = sum; pay = total × rate rounded to cents.
- Names: deduped (case-insensitive), cut to 80 characters, max 100.
- File: `timesheets.pdf`.

**Passes:**
- 19 real PDFs. Preview = PDF for dates, rows, hours and totals in 17/17 English cases (calc-check.json `preview_eq_pdf_dates`).
- Letter 612×792 and A4 595.28×841.89 exact. A 31-day month fits one page on both. Weekends shaded.
- Signature lines on every page.
- No ad text in the PDF. The only extra line is "Created with FreeDailyPro.com".
- Overnight with break, the leap year (29 Feb 2028) and month lengths are correct.
- Duplicate merge message: "1 repeated name was merged, so each person gets one sheet."
- Break ≥ shift warning: "The break (30 min) is as long as the shift (30 min), so no hours are counted…".
- Empty date blocks the download and isn't charged.
- EUR/JPY/SAR and de/ja/ar dates are formatted by Intl correctly.
- HTML-like and formula-like text prints literally.
- Privacy: canary names, title, project and rate are in no request or storage. The largest POST is 443 B in the probe and 12.5 KB across runs (ads/analytics).
