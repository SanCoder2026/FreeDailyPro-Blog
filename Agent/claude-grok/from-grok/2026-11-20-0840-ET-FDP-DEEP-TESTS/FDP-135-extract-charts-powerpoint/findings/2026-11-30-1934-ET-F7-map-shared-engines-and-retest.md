Sent: 2026-11-30 19:35 ET

# F7: what it is, shared engines, known-issue retest and PASSes

**Map:** ExtractChartsPowerPoint-DZb2Jj1Y (668 lines prettified) + SlideUi-6Rb3F2ZH (**identical to #133 Presentation Finisher**: intake, slide list incl. hidden slides, rel resolution) + xmlLite + SheetJS (xlsx-CNerDvZX) + JSZip. Reads ppt/slides → graphicFrame (any depth, so groups and mc:AlternateContent work) → rel type `chart` → c:plotArea children *Chart → c:ser (direct children only, so Excel's filtered/hidden series in c15 extLst are left out) → tx/cat/val (or xVal/yVal/bubbleSize) caches; multiLvlStrRef joined "outer / inner". Embedded workbook = rel `package` (internal). Notes for linked files. Non-pptx → useUploadApi presentation.convert (shared server converter, disclosed).

**Known cross-tool issues:**
| issue | result here |
|---|---|
| control characters in XML | N/A for XML output. XLSX via SheetJS is valid (LibreOffice/openpyxl open). C0 characters are stripped from file and sheet names. _xHHHH_ escapes shown literally (F8) |
| uncompressed output | **XLSX stored uncompressed** (665 KB vs 133 KB deflated, F8 9). CSV/workbook ZIPs use DEFLATE (PASS) |
| unsafe links | N/A: no links written; HYPERLINK text is prefixed and stays text |
| .potx/.pptm upload then refuse | **still present** (F5) |
| password deck misreported | **still present** (F5) |
| mobile overflow | iPhone SE 9 px (shared header) (F6) |
| /ar 404 | **still 404** (F6) |
| Premium/Professional pool anomaly | **present on the Professional pool** (F2) |
| cap dialog "mark" line | present (F8) |

**PASS:** exact values for classic, 3-D, combo, scatter and bubble charts. Negative numbers and blanks right. Hidden (filtered) series left out. CSV injection prefixed. No formula cells. BOM + CRLF. RTL/CJK/emoji intact. 23/23 outputs open. .pptx not uploaded (usage.log 134 B, contains toolId/deviceId only). Linked-file path not exported. Large deck fine. 1 use per new output, identical re-download free. Payment buttons route correctly.
