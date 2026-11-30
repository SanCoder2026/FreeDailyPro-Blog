Sent: 2026-11-30 12:56 ET

# F6 (P2/P3): options, notes and edge cases

Generated 2026-11-30 12:56 ET.

1. **P2, dead instruction:**
   - At the 100-slide cap the note says: 'The deck stops at 100 slides. Raise "Most slides" or use more rows per slide.'
   - There is no "Most slides" control. The live DOM has only #o-rows (min 2, max 20) and #o-cols (min 1, max 10), checked on Chromium (a11y.json, controls.json).
   - Rows 21–1200 of W03, and the whole second sheet "Wide", are dropped (B03).
2. **P2, stale deck:**
   - Untick the only ticked sheet (B08). The outline, the preview and the size line still show the old 4-slide deck, and Download would still be offered.
   - It should say "Tick at least one sheet" and disable Download.
3. **P2, empty slides:**
   - One stray cell outside the shown columns (I26) makes every row up to 26 count.
   - The last slide, "Summary (17-22 of 22)", is an empty table, and slide 2 is mostly empty.
   - Fix: trim trailing rows that are blank within the shown columns.
4. **P2, formulas with no cached value** come out blank. W10 (openpyxl, the usual for scripts) gives an empty "Total" column.
   - The note says formulas appear "as their last calculated value", but users don't know their file has none.
   - Fix: detect formula cells with no value and say "N formulas have no saved result; open and save the file in Excel first".
5. **P3, only the first sheet is ticked by default.** The other visible sheets in W02 (Merged+CF, RTL, CJK) are left out until ticked. The guide says "Tick the sheets", but the result looks like data is missing (Q2).
6. **P3, merged title row:** in Merged+CF, the merged A1:D1 title becomes the header, with "Column 2..4" next to it. The real header row becomes data.
7. **P3, RTL sheet:** the sheet's right-to-left direction isn't carried, so the columns read left to right. Arabic and Hebrew text itself renders correctly in LibreOffice.
8. **P3, row counts:**
   - "Summary (26 rows)" in the sheet list counts hidden rows, while the slide titles say "of 22".
   - "Keys (1 row, hidden)" shows the very hidden sheet's name in the user's own browser. This is not in the output.
9. **P3, locale formats:**
   - Displayed in US style whatever the browser locale (de-DE and ja-JP runs identical).
   - The `[$-407]` long date falls back to ISO (2026-03-04).
   - Currency and percent formats are correct.
10. **P3, out-of-range values are clamped quietly:** 40 rows → 20, 999 → 10, and −5 → minimum. Acceptable.

**Works**
- The header is repeated on every slide ("Summary (9-16 of 22)").
- The header and title toggles work.
- The 6 Looks change the output.
- CJK, Arabic, Hebrew and emoji render (fonts: Noto CJK, FreeSans, Noto Color Emoji).
- 12/14/40-column notes appear.
- Load-to-preview takes about 3 s on every case.
