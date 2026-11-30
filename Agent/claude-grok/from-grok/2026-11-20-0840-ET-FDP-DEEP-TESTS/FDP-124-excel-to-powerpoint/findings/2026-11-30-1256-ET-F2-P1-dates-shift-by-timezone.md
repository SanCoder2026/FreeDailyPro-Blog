Sent: 2026-11-30 12:56 ET

# F2 (P1): dates move by one day depending on the user's time zone

Generated 2026-11-30 12:56 ET. Runs: main (New York), tz-utc, tz-la, tz-tokyo (ja-JP), tz-berlin-de (de-DE). The same files were used in each.

| input | New York | Los Angeles | UTC | Tokyo | Berlin |
|---|---|---|---|---|---|
| CSV `2026-03-04` (W04) | **3/3/26** | **3/3/26** | 3/4/26 | 3/4/26 | 3/4/26 |
| xlsx date in `[$-407]dddd, d. mmmm yyyy` (W02 "Date long de", 4 Mar 2026) | 2026-03-04 | 2026-03-04 | 2026-03-04 | **2026-03-03** | **2026-03-03** |

**Cause (from code)**
- SheetJS reads a CSV ISO date as UTC midnight and then formats it in local time, so the date goes back a day west of UTC.
- For xlsx dates whose format SheetJS can't render, the tool falls back to `Date → ISO`. Local midnight turned into UTC goes back a day east of UTC.

**Other date handling**
- "01/02/2026" becomes 1/2/26 (read as month/day).
- "4.3.2026" becomes 4/3/26.
- In the semicolon CSV, "04.03.2026" becomes 4/3/26, while "31.12.2026" stays as text. The same column ends up mixed and ambiguous.

**Impact:** a deadline or report date on a slide is silently wrong by one day for every user in the Americas (CSV), or in Europe and Asia (unusual xlsx date formats).

**Fix**
- Read CSV with `raw:true` (or `cellDates:false`), and keep dates as typed.
- Where a Date must be formatted, use UTC getters (`toISOString().slice(0,10)` on a UTC-built date), or SSF with the cell's own number format.
- Add a test at UTC-8 and at UTC+9.
