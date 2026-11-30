Sent: 2026-11-30 15:47 ET

# F3 (P2): the theme name is not sanitised; a pasted control character makes the file unreadable

Generated 2026-11-30 15:47 ET. *sim* outputs.

## What happens
- **Control characters.** The font fields reject `< > " &` and control characters ("A font name has characters that are not allowed…", A14). The theme name field only checks length (80, A17).
  - A name pasted with Ctrl+V that holds a vertical tab (U+000B, as Word uses for a line break in a title) is accepted with no message: `"Q3\u000bBrand Review"` (live/paste/paste.json; also typed with insertText).
  - It is written raw into theme1.xml (`name="Q3<VT>Brand Review"`) and docProps/app.xml. Both become invalid XML (lxml: "invalid character in attribute value" / "PCDATA invalid Char value 11"). A13 does the same with U+0001.
  - **LibreOffice cannot open the result:** "Unspecified Application Error", no PDF, for both the .potx and a .pptx copy. Desktop PowerPoint is expected to offer a repair; that is a rerun row.
- **Double escaping in app.xml.** Name `R&D <Brand> "Q3" 'x'` (A12) is escaped correctly in the theme, but docProps/app.xml TitlesOfParts gets `R&amp;amp;D &amp;lt;Brand&amp;gt;…`, so File → Properties shows `R&amp;D &lt;Brand&gt;…`.
- **No unescaping on read.** Re-opening that template (X01) shows the theme name as `R&amp;D &lt;Brand&gt; &quot;Q3&quot; 'x'` in the info line and in the name field.
- **Invisible characters in font names.** A font name with a no-break space and a zero-width space (A18) is accepted and written as typed, so no computer will match it and the text falls back silently.

## Fix
- Apply the font rule to the name too: strip C0 controls (keep tab → space), NBSP → space, drop zero-width characters, trim.
- Escape once when writing app.xml.
- Unescape XML entities when reading the theme name and fonts.
- Retest: test-cases T3.
