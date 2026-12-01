Sent: 2026-11-30 19:57 ET

# F8: what it is, shared engines, known-issue retest and PASSes

**Map:** ExtractFromPowerPoint-9L0vCcn6 + SlideUi-6Rb3F2ZH (the same file as #133/#135: intake, slide list, `Z()` slide text reader, `Ne()` notes reader) + xmlLite + JSZip + the docx library (lazy). Three outputs: **Pictures** (ZIP, STORE, originals named slideNN_imageN.ext, template_ for design-only), **Text** (.txt or .md, optional notes under each slide, optional hidden slides), **Speaker notes** (.txt/.md/.docx). Extract builds the file in the page, and Download is the gated step (usage.log carries no file bytes). Non-.pptx inputs go through presentation.convert (disclosed).

**Known cross-tool issues:**
| issue | result |
|---|---|
| hidden/off-slide content | **leaks** in Text and Pictures (F1) |
| EXIF/GPS in pictures | **kept** (F2) |
| control characters | output is plain text/docx; a tab is kept, _xHHHH_ is literal (F5); the docx opens (python-docx/LibreOffice) |
| unsafe links | none written (PASS); Markdown passes raw text (F4) |
| .potx/.pptm upload then refuse | **still present** (F6) |
| password deck misreported | **still present** (F6) |
| mobile overflow | iPhone SE 9 px (F7) |
| /ar 404 | **still 404** (F7) |
| cap dialog mark sentence | **still present** (F3) |
| saving at 0 uses | Drive shows the cap dialog (PASS); cloud storage asks to sign in |

**PASS:**
- Hidden slides are left out by default, with a tick to include them and a "(hidden)" mark; this works for text, notes and pictures (the hidden slide's photo is excluded).
- Comments, comment authors, author/editor, custom properties and embedded files are not exported.
- RTL/CJK/emoji text intact in .txt/.md/.docx.
- 300-slide deck: 300 slide sections, 300 notes in Word, 51/51 pictures.
- Picture de-duplication and cropping are disclosed.
- The .pptx is not uploaded (largest POST for .pptx inputs < 2 KB).
- Outputs are identical in Chromium, Firefox and WebKit (txt/md); ZIP/docx differ only in timestamps.
- Day Pass goes to the email prompt and Monthly to Stripe (stopped).
