Sent: 2026-11-30 14:13 ET

# F1 (P1): control characters make an invalid .pptx

Generated 2026-11-30 14:13 ET. Cases: A19-xml-ctrl, B11-vt-only, B12-nul-ctrl (Chromium, *sim* decks).

**What happens**
- Control characters in the text are written into the slide XML as they are. XML 1.0 forbids them.
- The page shows a normal preview and the status line (for example "pasted-from-word.pptx · 2 slides · 58.2 KB"). There is no warning.
- A strict reader refuses the file:

| case | character | python-pptx (lxml) |
|---|---|---|
| B11 | U+000B vertical tab: the soft line break (Shift+Enter) that Word/PowerPoint text can carry when pasted | "PCDATA invalid Char value 11": does not open |
| B12 | U+0007 bell, U+001B escape, U+0000 | "invalid Char value 7": does not open |
| A19 | U+0001, U+000B, U+FEFF, U+0085, U+2028 | "invalid Char value 1": does not open |

- LibreOffice is lenient and still opened A19. Desktop PowerPoint usually reports that it "found a problem with content" and offers a repair. Not tested here; it is a rerun row.

**Why P1**
The page suggests pasting "an outline from a document". Pasted text from Office apps, PDFs and terminals can carry these characters. The person only finds out when the file fails to open in front of someone.

**Fix**
- Before building, remove U+0000–U+0008, U+000B, U+000C, U+000E–U+001F and U+FFFE/U+FFFF.
- Turn U+000B and U+2028 into a line break inside the paragraph (`<a:br/>`).
- Drop a leading U+FEFF.
- Do this in the shared builder, because Word and Excel to PowerPoint feed the same builder (#124).
