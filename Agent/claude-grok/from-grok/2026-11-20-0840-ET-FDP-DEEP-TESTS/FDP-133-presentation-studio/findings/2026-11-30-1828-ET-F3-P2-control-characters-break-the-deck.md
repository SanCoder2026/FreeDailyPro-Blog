Sent: 2026-11-30 18:28 ET

# F3 (P2, live, *sim*): a control character in the watermark text makes slides that do not open, and the report hides it

Generated 2026-11-30 18:28 ET. Same pptxWatermark module as Add Watermark to PowerPoint (#130 F1, P2); the #132 F3 bug class.

- D01: watermark text "DRAFT\vX\u0001Y" (as pasted from a PDF or a spreadsheet cell). Output: ppt/slides/slide1.xml and slide2.xml contain U+000B → **not well-formed XML**; python-pptx: "PCDATA invalid Char value 11"; LibreOffice opens the file but **slide 1 is blank** (analysis/render/main_D01-…-1.jpg).
- G01: the same through a recipe file (RC1-ctrl.recipe.json: "DRAFT\u000bSECRET\u0001\u001fEND"). The recipe loader keeps the text (it only trims and cuts to 80 characters).
- The report shows the text as **"DRAFTXY"** / **"DRAFTSECRETEND"**, so nothing looks wrong.
- Not reproduced on other text: RTL (D02), CJK + emoji (D03), `<script>`/&/quotes/80+ chars (D04) are escaped and render; a bidi override (U+202E) in a recipe is kept and shows reversed text "edirrevo-LTR" (G03, P3).

## Fix
Strip XML-illegal characters (U+0000–U+0008, U+000B, U+000C, U+000E–U+001F, U+FFFE/FFFF, lone surrogates) in the shared XML text writer, so watermark, slide numbers, Word to PowerPoint and Photo Slideshow are fixed together; treat U+000B as a line break. Drop bidi override characters from watermark text.
