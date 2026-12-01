Sent: 2026-11-30 19:35 ET

# F3 (P2): dates and number formats are lost

**Intent:** the numbers come back as the chart showed them, ready to reuse.
**Why it matters:** a monthly chart's axis turns into 46023.0, 46054.0…; percentages become 0.25; currency loses its symbol. The user has to rebuild it, which defeats the tool.

**Evidence (L03, real download; analysis/render/T03-xlsx-in-libreoffice-*.png; analysis/ana135.json):**
- Chart "Dates and formats": date categories (formatCode m/d/yyyy in the cache) → **"46023.0", "46054.0", "46082.0" stored as text** in XLSX and CSV.
- Series with formatCode 0% → 0.25 / 0.5 / -0.125 with no format. "$"#,##0.00 → 1234.5 / -99.99 with no format.
- Numeric categories ("1".."40", years) are stored as **text** in XLSX (green-triangle numbers).
- `#N/A` in the cache becomes an empty cell, the same as a real gap.
- The XLSX has no column widths and no header style, so text is cut off in LibreOffice/Excel.
The code (vt/z) keeps only `Number(v)` and ignores `c:formatCode` on numRef/numCache.

**Fix:** read formatCode per series/category. Write date categories as real dates with that format. Apply the number format to value cells (SheetJS `z`). Keep numeric categories as numbers. Write #N/A as an error cell or "#N/A" text with a note. Bold the header, freeze row 1, set column widths.
**Retest:** T03 slide 3 → A2 is a date showing 1/1/2026, B2 shows 25%, C2 $1,234.50; slide 7 row 3 shows #N/A.
