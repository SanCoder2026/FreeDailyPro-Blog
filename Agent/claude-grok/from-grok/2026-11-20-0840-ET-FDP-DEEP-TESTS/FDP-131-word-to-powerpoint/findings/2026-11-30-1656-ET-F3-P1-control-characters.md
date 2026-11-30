Sent: 2026-11-30 16:56 ET

# F3 (P1, known #126 F1, unchanged): control characters make an invalid .pptx

Generated 2026-11-30 16:56 ET.

| case | source | written into slide XML | python-pptx | LibreOffice |
|---|---|---|---|---|
| B02 | .docx with `&#x01;`, `&#7;`, `&#27;`, `&#xFFFE;` in `<w:t>` (some generators write these; the reader decodes them) | U+0001, U+0007, U+001B, U+FFFE raw | **fails** ("invalid Char value 1") | opens, but **slide 2 is empty**: both paragraphs are dropped silently (key-slides.png) |
| B03 | .docx with raw U+0001 | U+0001 raw | **fails** | opens |
| A04 | U+000B typed or pasted into the outline (Shift+Enter text from Word/PowerPoint) | U+000B raw | **fails** ("invalid Char value 11") | opens |

- U+000B coming from the .docx itself is folded into a space (the reader collapses whitespace), so a normal Word file is safe; the outline editor is not.
- No warning on the page; the size line reads normally ("2 slides · 58.4 KB").
- Same bytes on 5 engines (B02).

## Fix
As #126 F1: strip U+0000–U+0008, U+000B, U+000C, U+000E–U+001F, U+FFFE/U+FFFF (and lone surrogates) in markdownDeck before writing; U+000B/U+2028 → `<a:br/>`. One fix covers Word, Excel and Markdown to PowerPoint. Retest: test-cases T3.
