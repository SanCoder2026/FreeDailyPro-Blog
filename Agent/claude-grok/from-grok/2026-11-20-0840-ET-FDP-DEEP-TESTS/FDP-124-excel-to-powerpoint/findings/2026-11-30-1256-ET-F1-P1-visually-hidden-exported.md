Sent: 2026-11-30 12:56 ET

# F1 (P1): content that is visually hidden, but not flagged hidden, goes onto the slides

Generated 2026-11-30 12:56 ET. Source: W01-privacy.xlsx (fake canaries SECRET-*-124). Runs: main, extra, ff, wk, iphone13, pixel7 (*sim* blobs).

**What happens**
- **Row 9:** height 0 and no hidden flag (`ht="0" customHeight="1"`). In Excel it can't be seen. Its text "SECRET-ZEROHEIGHT-124" appears on slide 2 at the default settings, on every engine.
- **Column H:** width 0 and no hidden flag. It is left out at the default of 6 columns. Once "Most columns" is raised to 8 or more (A02, A10), "SECRET-ZEROWIDTH-124" appears.
- **White text:** a white-font cell ("SECRET-WHITE-124") becomes black table text.
- **Outside the print area:** "SECRET-OUTSIDE-PRINT-124" (I26) is included when columns are raised. It also makes the rows run to 26, so the last slide is 6 empty rows (see F6).

**Why P1 and not P0**
- Everything flagged as hidden is left out on every engine and with every option:
  - hidden rows, hidden columns, autofilter-filtered rows and collapsed group rows;
  - hidden sheets and very hidden sheets;
  - comments and comment authors;
  - workbook author, title, company, manager, keywords and custom properties;
  - defined names, and the external file:/// link path.
- That matches the page's promise. These items were never seen in any of the 81 captured decks or any outline.
- The leaked rows are visible in the outline and the preview before Download.
- The notice says "colours … are not carried over".
- Q1 asks whether Santosh wants this treated as P0.

**Mismatch with the page:** "Hidden sheets, rows and columns are left out." Users who hide a row by dragging it to 0 height, or by colouring it white, will reasonably believe it is hidden.

**Fix**
- Treat row height < 1 pt and column width < 0.5 char as hidden.
- When font colour equals fill colour (or is white on no fill), warn: "N cells have text you can't see in Excel (white or same-colour font). They will show on the slides."
- Optionally limit the range to the print area when one is set.

**A formula that shows a hidden sheet's value is not a leak:** it displays the same value in Excel ("SECRET-FROM-HIDDEN-SHEET-124").
