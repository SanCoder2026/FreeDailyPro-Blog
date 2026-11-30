Sent: 2026-11-30 16:56 ET

# F8 (P3): conversion fidelity and polish

Generated 2026-11-30 16:56 ET.

- **Style-based list levels flattened:** "List Bullet 2" / "List Bullet 3" paragraphs (levels set by the style, not the paragraph) become top-level bullets (A01). Paragraph-level numbering with ilvl 0/1/2 nests correctly (B06).
- **Nested tables lost:** text of a table inside a table cell disappears with no note (A01 slide 7: the cell shows "9", the 2×2 inner table is gone). Merged cells are padded correctly.
- **Backslashes:** `\\fdp131-canary.invalid\share` shows as `\fdp131-canary.invalid\share` (one backslash eaten by Markdown escaping); `C:\temp\*` is kept.
- **Plain lines mode** inserts a zero-width space (U+200B) before lines that look like Markdown (A02); invisible, but it travels into copied text and search.
- **Pictures are never carried over** (counted and disclosed). Word for the web's Export to PowerPoint and most online converters keep pictures; a "pictures on their own slides" option would close the gap (Q5).
- **Scripts:** Arabic/Hebrew render right-to-left in LibreOffice but the paragraphs stay left-aligned; all runs are lang en-US with Calibri for latin/ea/cs. CJK and emoji render. Check in PowerPoint (rerun row).
- **Endnotes** are not checked by the note: only word/footnotes.xml is looked at, so a document with endnotes only gets no note.
- **Long documents:** 669 slides from a 200-section report with no prompt (F4).
- Retest: test-cases T8.
