Sent: 2026-11-30 20:27 ET

# F2 (P1): a control character in "Replace with" produces a broken .pptx

**Evidence:** Replace "Tom" with `A\u000BB\u0007C\u0000D\uFFFEE` (as pasted text). The page says "1 replacement made", and a **real download** (c-ctrl, 20:04 ET) was charged a trial use.
- `ppt/slides/slide2.xml` is **not well-formed XML** ("PCDATA invalid Char value 11"). python-pptx refuses to open the file.
- LibreOffice opens it but **silently drops the whole line** ("Special: R&D <team> … Tom & Jerry" is missing from slide 2).
- Chromium and WebKit keep every character. Firefox strips C0 characters from the input but keeps U+FFFE, which is also invalid ("Char value 65534"). All 3 engines produce a broken file.
- Desktop PowerPoint is expected to ask to repair or refuse the file (rerun row).
- Cause: the replace path escapes only `& < >` (pptxMutate `x`); it never removes characters XML 1.0 forbids.

Pasted text from PDFs, terminals and some CMS fields does carry \v, \u0007 and U+FFFE. The tool's own reader treats `_x000B_` as PowerPoint's soft line break.
**Fix:** in the replace text, turn \v into a line break (`<a:br/>`) or a space, drop other C0 characters and U+FFFE/U+FFFF, and say so ("1 invisible character removed"). Validate the XML before offering Download.
**Retest:** the same case → slide2.xml parses; python-pptx and LibreOffice show "AB C D E" or similar; the line is kept.
