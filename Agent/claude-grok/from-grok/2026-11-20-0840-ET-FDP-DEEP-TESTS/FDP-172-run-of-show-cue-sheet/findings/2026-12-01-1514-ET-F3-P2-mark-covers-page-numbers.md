Sent: 2026-12-01 15:15 ET

# F3 (P2) — Trial mark covers the page number; PDF title empty; CJK/Arabic as images

## Intent
The printed sheet should be readable, searchable, and have a visible page number. The trial mark should not hide it.

## What we saw (real official PDFs)
Landscape Letter (792×612), pdf-lib, Helvetica. Heading is the Title box. Date is formatted with UTC noon of the session day (Thursday, November 12, 2026 and Friday, November 13, 2026 were correct). Column headers repeat on page 2. Long notes wrap in Cue / notes. Checkboxes draw. Trial line **"Created with FreeDailyPro.com"** is a bottom-right pill on every page.

The page number is drawn at x≈740–756, y≈585–596 (`1 / 2`, `2 / 2`, and `1 / 1` on the typed-times PDF). The mark text sits at x≈652–770, y≈582–593. They overlap. In the rendered pages the page number is not visible under the pill. This is the header/footer collision check, reproduced. The last cue row on the rich 2-page sheet sits well above the mark and is not covered. PDF document title metadata is empty.

CJK (`東京 花子 開場`, `通訳あり`) and Arabic (`مريم حسن`) are visually readable images (3 images on rich page 1, 2 on page 2; 4 on the typed-times page) and are **absent from the text layer** (Arabic names collapse to " remarks" in extracted text). Accented Latin (`José García`) is in the text layer. A formula-looking title `=HYPERLINK("http://evil.example","x")` is printed raw (there is no CSV export, so this is a copy-paste risk, not an unescaped CSV).

Ctrl+P of the tool page (DOM, `live/dom/ctrlp-page.pdf`) has **no** trial mark, but it is the form (tiles, warning, project bar), not the landscape cue table, so it is not a useful unmarked copy of the official sheet.

## Suggested change
Move the page number to the bottom-left (or above the mark), set the PDF Title to the cue-sheet title, and embed a Unicode font (or the same image fallback plus a hidden text layer) so CJK and Arabic copy and search.
