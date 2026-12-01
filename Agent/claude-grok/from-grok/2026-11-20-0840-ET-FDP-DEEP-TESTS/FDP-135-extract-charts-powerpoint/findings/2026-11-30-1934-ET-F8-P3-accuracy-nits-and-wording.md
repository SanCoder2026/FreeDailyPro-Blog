Sent: 2026-11-30 19:35 ET

# F8 (P3): accuracy nits and wording

1. **Visible apostrophe in the Excel file:** text starting with = + - @ tab gets a leading ' in XLSX too (e.g. "'-2+3", "'@cmd", series "'@Mentions", "'=SERIES-NAME()"). In XLSX a string cell never runs as a formula, so the apostrophe is just damage that shows (render T03). Keep the prefix for CSV only. In XLSX write a plain string cell (optionally with quotePrefix style).
2. **Multi-level categories:** the outer label is joined only on the row where it is stored ("2025 / Jan", then "Feb", "2026 / Jan"). Carry the outer label forward ("2025 / Feb"), or write two category columns.
3. **_xHHHH_ escapes** in cached text (e.g. _x000B_) are exported literally. Decode them, and drop C0 characters.
4. **OLE workbook misreported:** a chart whose data is an embedded OLE .xls is told "The chart's workbook is linked from another file, which is not inside this presentation". It is inside. Say "an older embedded workbook (.xls)".
5. **Hidden slides:** a chart on a hidden slide is exported with no mark (HIDDEN-SLIDE-SECRET-135 in all 3 outputs). Extract from PowerPoint skips hidden slides unless ticked. Here, at least tag the card "hidden slide", and consider an "Include hidden slides" tick to match.
6. **Type labels** omit stacked / 100% / clustered ("Bar chart" for stacked bar).
7. **Cap dialog:** "Either pass removes the 'Created with FreeDailyPro.com' mark from your PDFs and images". This tool adds no mark. Show tool-relevant benefits (shared, as #134).
8. **Page text:** "Old .ppt files: open them in PowerPoint and save as .pptx first" (wrong, F5). "The result has not been checked in desktop PowerPoint" (the output is Excel/CSV; say "in Excel").
9. **Excel file not compressed:** the XLSX is written with every part *stored* (SheetJS write without `compression: true`). T09: 665 KB, and 133 KB when the same parts are deflated (5× smaller); Z00: 16 KB. The CSV and workbook ZIPs are deflated. This is the shared "uncompressed output" issue, here on XLSX. Fix: `write(wb, {type:"array", bookType:"xlsx", compression:true})`.
