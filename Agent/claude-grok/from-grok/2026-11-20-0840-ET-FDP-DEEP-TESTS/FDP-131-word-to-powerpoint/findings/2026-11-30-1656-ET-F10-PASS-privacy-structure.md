Sent: 2026-11-30 16:56 ET

# F10 (PASS): privacy, structure and engines

Generated 2026-11-30 16:56 ET. *sim* outputs checked with scripts/ana131.py, LibreOffice and python-pptx.

- **No upload:** no POST with file data for any input (.docx, password, legacy formats); only insight/funnel hits. Consistent with "Nothing is uploaded".
- **Not leaked:** deleted tracked text, comments and comment authors, footnotes, endnotes, text boxes, headers, footers, and the document's author/last-modified-by/comments/keywords/subject/category (output core.xml creator, lastModifiedBy, subject are empty).
- **Pictures** are not embedded, so no EXIF/GPS reaches the deck (the photo's GPS stays out).
- **Structure:** Title/Subtitle → cover; Heading 1 (or Heading 2 with section slides) → slides; long sections continue as "(cont.)"; tables → native table slides split by rows, `|` escaped; bold/italic kept; Markdown-looking text is escaped and shown literally; bare http(s) URLs linked, bare file:// and UNC not.
- **Scripts:** Arabic, Hebrew, Japanese, Chinese, Korean and emoji text all present and rendered.
- **Opens:** 10/10 Chromium outputs open in LibreOffice (669-slide deck too); 7/10 in python-pptx (B02, B03, A04 fail: F3).
- **Engines:** A01, B02, B05 byte-identical on Chromium, Firefox, WebKit, iPhone 13 and Pixel 7.
- **Storage:** localStorage keys usage/device/recent tools only; IndexedDB empty; reload returns to the drop zone.
