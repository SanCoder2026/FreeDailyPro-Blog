Sent: 2026-11-30 17:48 ET

# F3 (P1): a control character in a caption or the title makes a deck LibreOffice cannot open

Generated 2026-11-30 17:47 ET. Case B02: captions "VT\u000Bhere BEL\u0007 NUL\u0000 ESC\u001B", "FF\u000C U+FFFE LS\u2028 zw\u200B"; title "T\u0001itle", subtitle "S\u0008ub". Typed with Playwright `fill` (a paste from a PDF or Word can carry U+000B and U+000C).

| engine | invalid XML parts | python-pptx | LibreOffice |
|---|---|---|---|
| Chromium, WebKit, iPhone 13, Pixel 7 | core.xml (title), slide1 (title/subtitle), slide2/3 (caption **and** alt text attribute) | **refuses** | **"Unspecified Application Error", no file** |
| Firefox (its input drops most of them) | slide3 (U+000C in the alt text) | refuses | opens |

- The page says nothing; status "3 slides · 36.1 KB" and Download is offered.
- B01 (& < > " ' `</a:t>` `]]>` `&amp;`, RTL, CJK, emoji, ZWJ sequences): escaped correctly, no injection. So it is only the XML-illegal range.
- Desktop PowerPoint not available here: rerun row (expect a repair prompt or refusal).
- **Same class as #126 F1 / #130 F1 / #131 F3**, here through pptxgenjs `addText` and `altText` and `pres.title`.
- **Fix:** strip U+0000–U+0008, U+000B, U+000C, U+000E–U+001F, U+FFFE/FFFF from captions, title and subtitle before building (U+000B → line break); one sanitizer in the shared builder.
