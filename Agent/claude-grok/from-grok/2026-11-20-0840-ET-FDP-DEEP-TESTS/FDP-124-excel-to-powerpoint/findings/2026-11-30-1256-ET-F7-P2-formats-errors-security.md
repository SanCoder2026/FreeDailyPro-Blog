Sent: 2026-11-30 12:56 ET

# F7 (P2): input formats, errors and parser version

Generated 2026-11-30 12:56 ET.

| input | result | ok? |
|---|---|---|
| .xlsx, .xls (LibreOffice-made), .csv with or without BOM, semicolon .csv | converted | yes (F3 for no BOM) |
| .ods | toast '"W08-privacy.ods" can't be used here. This tool takes .xlsx .xls .csv files.' in 61 ms | clear |
| .xlsm (copy of W02) | the same refusal | P3: Excel to PDF accepts .xlsm, and SheetJS reads it |
| .tsv | the same refusal | P3 |
| password-protected .xlsx (msoffcrypto) | "…may be damaged or password protected (password-protected files are not supported)." in 75 ms | clear |
| truncated .xlsx, renamed text file, 0-byte file | "could not be read…" / "This is not a spreadsheet file. Use .xlsx, .xls or .csv." | clear |
| 26 MB .csv | "This workbook is larger than 25 MB…" in 47 ms | P3: the drop zone says "Large files (over 50 MB) may take longer" |
| .xlsb, real pivot tables | not tested: no generator on the box | — |

**Note on the harness:** the main run logged 120–140 s for the .ods and password cases. That was my harness waiting for a slide-count line. A direct timing probe (timing.json) shows feedback within 75 ms.

**Security hygiene (P2):**
- The page ships SheetJS **0.18.5** (xlsx-CNerDvZX.js, `version="0.18.5"`). That version is affected by:
  - CVE-2023-30533 (prototype pollution when reading a crafted file, fixed in 0.19.3);
  - CVE-2024-22363 (ReDoS, fixed in 0.20.2).
- Files are the user's own and the code runs only in their tab, so the risk is low. It's still worth upgrading to the current SheetJS build from cdn.sheetjs.com (the npm package stopped at 0.18.5).
- Excel to PDF and other tools that use the same chunk should be upgraded too.
- Exploitability was not tested.
