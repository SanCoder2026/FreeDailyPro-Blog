Sent: 2026-12-01 04:42 ET

# F2 (P2): number reading, CSV import and the roster round trip (sim-module) 2026-12-01 04:42 ET

Deductions use the site money parser (strips `$`, commas and spaces, then reads a number). The CSV importer reads salary and rate with `Number(text.replace(/[$,]/g,""))`.

| where | typed | Desk reads | expected |
|---|---|---|---|
| deduction | 1.234,56 | **$1.23** | $1,234.56 or refuse |
| deduction | €50 | **$0.00** | refuse |
| deduction | 1,5 | **$15.00** | $1.50 or refuse |
| money | 52.000 / 1e3 | $52.00 / $1,000.00 | refuse or ask |
| CSV salary | 52.000 | **$52 a year** | $52,000 or refuse |
| CSV salary | 1.234,56 | $1.23 | refuse |
| CSV salary | €48000 | **$0** | refuse |
| CSV hourly | 18,50 | **$1,850 an hour** | $18.50 or refuse |
| CSV start date | 02/11/2026, 2026-13-01 | **blank, silently** | report the row |
| CSV state | California / Texas | CA / **TE** | CA / TX or refuse |
| CSV type | seasonal | full-time, silently | report |
| CSV frequency | fortnightly | biweekly default, silently | biweekly is right by luck; report |
| CSV both salary and hourly | both filled | the last column wins | report |
| CSV row with no name | 1 row | skipped; message says only "Added N people." | "Skipped 1 row: no name" |
| CSV formula text | `'=cmd\|calc` | `=cmd\|calc` (leading `'` removed) | fine: re-escaped on export |

**Round trip loses every pay rate.** The Desk's own `roster.csv` writes a "Pay rate" column (plus Pay type). The importer only knows "annual salary/salary" and "hourly rate/rate", so re-importing the Desk's own file sets **every pay rate to 0 and every pay type to salary**. Address and notes are not in the CSV at all. The JSON "Import roster file" is the only lossless path.

Fix: read numbers with the locale-aware parser, refuse what isn't a plain amount, accept the exported header names, and list skipped or changed rows after an import.
