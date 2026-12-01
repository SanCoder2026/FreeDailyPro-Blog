Sent: 2026-11-30 19:35 ET

# F1 (P1, privacy): "Original workbooks (ZIP)" hands over hidden sheets, hidden rows/columns, comments, author and file paths without saying so

**Intent:** someone wants the numbers behind a chart and picks "Original workbooks" to get formulas too.
**Why it matters:** PowerPoint keeps the whole workbook a chart came from. People paste charts from real finance/HR files, so that workbook often holds whole other tables (salaries, customer lists), hidden helper sheets, reviewer comments and the author's name. The user sees none of this in PowerPoint. They download "the chart data", forward it, and the hidden data goes with it under their name.

**Evidence (real download, Chromium guest, 1 trial use; analysis/F1-original-workbook-contents.txt):** T05-embedded-private.pptx → T05-embedded-private-chart-workbooks.zip → slide-01-chart-1-chart-2-embedded-workbook.xlsx contains:
- sheets: Sheet1 (visible), **Salaries (hidden)** with SALARY-SHEET-SECRET-135 / 250000, **VH (veryHidden)** with VERYHIDDEN-SECRET-135 (a very hidden sheet can't be shown from Excel's menus);
- **hidden row 10:** "HIDDEN-ROW-SECRET-135 John Doe SSN 123-45-6789"; **hidden column F:** HIDDEN-COL-SECRET-135;
- **comment** on B2 by **"Jane Reviewer"**: "COMMENT-SECRET-135 do not share";
- docProps: **creator AUTHOR-SECRET-135, lastModifiedBy EDITOR-SECRET-135, title TITLE-SECRET-135**;
- a formula pointing at **\\fileserver\finance\[Payroll-SECRET-135.xlsx]** and a defined name "SecretName".

The same deck as "One Excel workbook" or "CSV" has none of it (Category/Cost, Team A 100, Team B 200): the default outputs are clean.

**What the page says:** the option hint reads "1 chart with the workbook PowerPoint keeps inside". The tip and FAQ say "with formulas and any extra/other sheets". Nothing mentions hidden sheets, hidden rows/columns, comments, authors or links, and nothing is counted or listed before download. The sister tool Excel to PowerPoint says "Hidden sheets, rows and columns are left out". Clean PowerPoint says "charts keep the spreadsheet data they were made from" but does not link here.

**Severity:** P1 and not P0, because the user picks an option labelled "Original" and the default outputs are clean. It is close to P0: a very hidden sheet and a hidden row are content the user cannot reasonably know about, and they are published as "the chart data". Q1 asks Santosh to confirm.

**Fix (outcome):** before the download, scan each embedded workbook in the browser (it is already unzipped) and say exactly what else it carries, for example: "This workbook also has 2 hidden sheets (1 very hidden), 1 hidden row, 1 hidden column, 1 comment by Jane Reviewer, the author name and a link to \\fileserver\…". Offer "Original, as is" and "**Clean copy**" (drop hidden/very hidden sheets, hidden rows/columns, comments, docProps people, external links and defined names that point at removed sheets). Make Clean the default. Add the same line to the FAQ, and link Clean PowerPoint ↔ this tool.

**Retest:** T05 → Original workbooks: the list appears; the Clean copy has 1 visible sheet, no comments, no creator, no external path; Original is unchanged.
