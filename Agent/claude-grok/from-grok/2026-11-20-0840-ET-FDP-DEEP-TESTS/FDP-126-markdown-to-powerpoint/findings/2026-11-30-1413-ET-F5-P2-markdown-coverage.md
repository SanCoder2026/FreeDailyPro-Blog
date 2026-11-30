Sent: 2026-11-30 14:13 ET

# F5 (P2/P3): Markdown support gaps and parser bugs

Generated 2026-11-30 14:13 ET. Cases A02–A05, A09, A10, A18; identical on Firefox, WebKit and both device runs (analysis/engines-identical.txt).

**Works well (PASS)**
- `#` makes a title slide (subtitle lines are joined) and `##` starts a new slide.
- `###`–`######` become bold accent subheadings.
- `---`, `***`, `___` and `- - -` start a new slide.
- Lists: `-`, `*` and `+` bullets; 5 nesting levels (deeper ones are flattened to level 4); tab indent; `1.` and `3)` numbered lists.
- Inline formatting: `**bold**`, `__bold__`, `*italic*`, `_italic_`, `` `code` `` in Consolas; snake_case_names and `2*3*4` are left alone, and escapes work.
- Fenced ``` code is kept as code, and `#`, `---`, `Note:` and `|` inside it stay literal.
- Tables, with or without outer pipes and with escaped `\|`.
- `> quote` becomes italic.
- Emoji (ZWJ, flags, skin tones), CJK and combining marks come through intact.
- All text sits in real title and body placeholders, so it is editable and Outline view works.
- Speaker notes: `Note:`, `Notes:`, `Speaker notes:`, `NOTE:` and `note:x`.
- Plain outline mode, and the 5 looks plus Your brand (colour, fonts, dark).

**Gaps**

| sev | item | evidence |
|---|---|---|
| P2 | **RTL:** Arabic and Hebrew paragraphs have no `rtl="1"`; they are left-aligned with the bullet on the left. Every run is `lang="en-US"`. | A10 render, ana-main |
| P2 | **No way to open a .md file:** no file input, no Google Drive. Markdown Editor has "Open .md file"; Word to PowerPoint has a drop zone and Drive. | side.json fileInputs 0 |
| P2 | **Text is lost on reload:** 614 characters before reload, 0 after. Nothing is kept in local or session storage. | side.json |
| P2 | **Pictures cannot be added at all.** Local and data-URI pictures are dropped too, and the warning calls them "given by web address". `<img>` tags and reference-style pictures are printed as text instead of being listed. | A07 |
| P3 | `***bold italic***` leaves `*…*` | A04 |
| P3 | `~~strike~~`, `==mark==`, `<u>`, sub/superscript printed literally | A04 |
| P3 | Setext headings (`===` / `---` underline) not recognised; `===` printed | A02 |
| P3 | `~~~` fences and 4-space indented code are not treated as code | A05 |
| P3 | Blank lines inside code blocks are dropped; no syntax colouring (the brief asked about highlighting: not offered) | A05 |
| P3 | Footnotes `[^1]` and their definitions printed literally | A09 |
| P3 | Math `$…$` / `$$…$$` printed literally | A09 |
| P3 | HTML (`<b>`, `<br>`, `<details>`) printed as tag text; entities `&amp;` not decoded | A09, A18 |
| P3 | Task lists keep "[ ]" / "[x]" | A03 |
| P3 | Ordered lists ignore the start number (`7.` shows as the next number) | A03 |
| P3 | Table cells lose bold, italic and links (FAQ: "Tables, bold, italics and links carry over"); column alignment (`:--:`, `--:`) ignored | A06 |
| P3 | `#NoSpace` and 4-space indented `##` become subtitle text | A02 |
| P3 | An invalid brand colour shows an error but leaves the previous deck in the preview and on Download | B05 |
| P3 | Every deck's docProps/app.xml says "Microsoft Office PowerPoint" (pptxgenjs default) | ana |
