Sent: 2026-11-30 16:56 ET

# F7 (P2/P3): password-protected documents and other Word formats

Generated 2026-11-30 16:56 ET.

| case | file | result |
|---|---|---|
| E02 | password-protected .docx | "This is not a .docx file. It may be damaged, or another kind of file renamed to .docx. (Old .doc files: …)" — wrong reason |
| E01 / E03 | empty / text renamed .docx | same message (fine) |
| E04 | .doc / .odt / .rtf (dropped) | toast: '"E04-legacy.doc" can't be used here. This tool takes .docx files.' No upload. |
| E05 | .docm (dropped) | same toast, although .docm is the same package format and readable in the browser |
| E06 | D01 saved as .DOCX (upper case) | works |

- Choosing them through the file input shows the same toast (live/pick.json); the toast disappears after a few seconds and the page stays on the drop zone.
- The tip and Details say "Old .doc files: open them in Word and save as .docx first". Users without Word (the main reason to use an online tool) have no path; Presentation Converter converts only presentations, and Universal File Converter (Premium) is not linked here.
- Nothing is uploaded for any input (no POST with file data) — consistent with "Nothing is uploaded".

## Fix
- Detect encrypted OLE files: "This document is password-protected. Remove the password in Word first."
- Accept .docm/.dotx (read like .docx, ignore macros).
- For .doc/.odt/.rtf either convert on the server with a clear notice (like Presentation Converter) or link Universal File Converter; see Q4.
- Retest: test-cases T7.
