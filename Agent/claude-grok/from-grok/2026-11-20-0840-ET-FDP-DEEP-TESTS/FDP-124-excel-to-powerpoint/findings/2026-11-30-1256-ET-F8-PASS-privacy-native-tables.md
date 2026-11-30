Sent: 2026-11-30 12:56 ET

# F8 (PASS): privacy, uploads and output format

Generated 2026-11-30 12:56 ET.

**Canary scan:** 81 captured decks (every part of each zip) plus every outline, across 10 runs.
- **Never present:**
  - HIDDEN-ROW, FILTERED, GROUPED, HIDDEN-COL, HIDDEN-SHEET, VERYHIDDEN;
  - COMMENT, COMMENT-AUTHOR;
  - AUTHOR, TITLE, COMPANY, MANAGER, KEYWORDS, DOCCOMMENT, CUSTOMPROP;
  - NAMEDRANGE, USER (external link path), SEMIS (";;;" format).
- **Present:** only F1's four, plus the visible formula result.

**Output metadata**
- dc:title is the file name ("W01 privacy").
- Creator and company are empty.
- Application is "Microsoft Office PowerPoint" (a pptxgenjs default; P3, it misstates the producer).
- No notes slides, no comments, no hyperlinks, no file: targets.

**Uploads**
- No file bytes left the browser. The largest POST was 443 bytes: insight.hit / funnel.hit telemetry with metric names only.
- No file name or content appeared in any POST body. A third-party ad tracker (admaster.cc) sent 0-byte POSTs.

**Tables**
- Real, editable PowerPoint tables: one `a:tbl` graphicFrame per data slide.
- The header row is filled with the Look's accent colour, with 12 pt text and BFBFBF borders.
- Not pictures. Charts are not carried (no ppt/charts, disclosed); W02's native column chart is dropped.
- The only media is 1 background picture per deck.

**Opens and renders**
- Every deck opens in python-pptx.
- In LibreOffice, A01, A03, B01-b3 and A05 (100 slides) render with the same page count as slides.

**Across engines:** Chromium, Firefox, WebKit, iPhone 13 and Pixel 7 found the same canaries and slide counts. Sizes were identical, apart from WebKit at +2 bytes on the CSV decks.
