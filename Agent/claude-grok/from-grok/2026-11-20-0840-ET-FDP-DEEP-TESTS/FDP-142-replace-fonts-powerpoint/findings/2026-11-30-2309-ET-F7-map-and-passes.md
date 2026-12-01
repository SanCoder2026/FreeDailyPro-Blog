Sent: 2026-11-30 23:10 ET

# F7: what the tool is, and what passed

Generated 2026-11-30 23:09 ET.

**Map (code):**
- UI ReplaceFontsPowerPoint-BCAxkWZm.
- Engine pptxFonts-vpNmzp5l:
  - parts `ppt/(slides|slideLayouts|slideMasters|notesSlides|notesMasters|handoutMasters|theme|charts|diagrams)/*.xml`;
  - elements `<a:latin|ea|cs typeface>`;
  - theme references (`+mj-lt` …) skipped;
  - theme roles from major/minor latin;
  - "embedded" = name in `<p:embeddedFont>`;
  - docProps/app.xml font names replaced by exact match.
- The output is built 500 ms after each choice. File name `<name>-fonts.pptx` (code).
- 15 picker fonts: Calibri, Arial, Helvetica, Times New Roman, Georgia, Cambria, Verdana, Tahoma, Trebuchet MS, Segoe UI, Courier New, Garamond, Century Gothic, Aptos, Gill Sans MT.

**Passed (live, *sim*/*dom*):**
- Privacy: .pptx never uploaded; largest POST in .pptx cases ≤ 9.3 KB (analytics, ads).
- Detection: slide runs, hyperlink run, table cells (4), chart, notes, master body style, layout, theme heading/body, notes-master theme, hidden slide, East Asian (SimSun, MS Gothic), complex script (Traditional Arabic, David), custom (Brand Sans Custom), `A&B Sans`, `Less<Than` (shown decoded).
- Counts: "17 fonts replaced in 21 places" = the table's sum; per-row steps 1→6 fonts / 1→6 places.
- Diff (ana142): only typeface values change. On replaced elements panose/pitchFamily/charset are dropped (right; they describe the old font). [Content_Types].xml is only re-serialised (quote style). Every other part is unchanged.
- Embedded: the replaced font's list entry, relationship and fntdata part are removed; the status says "1 embedded font copy removed". The brief's P1 condition is not met.
- Kept: title, author, comment, customXml, notes, hidden slide, hyperlink.
- Names: quotes, `< >`, control characters → "A font name cannot contain quotes, angle brackets or control characters."; "+…" → "cannot start with +"; blank → "Type the name of the new font."; field capped at 100; `C&D Sans` written as `C&amp;D Sans` (valid); same name → nothing built; an uninstalled font is accepted (the page warns that the opening computer needs it).
- Opens: every output without F1 opens in python-pptx and LibreOffice with the same page count (R1b s0–s3, R1c, R2, R3, B01). LibreOffice PDF fonts change as expected (Liberation Sans for Arial).
- RTL/CJK text intact; 300-slide deck fine; control-character file name shown and handled.
- Firefox and Chromium *sim* files have identical contents.
- Bullet fonts left alone, as the page says.
