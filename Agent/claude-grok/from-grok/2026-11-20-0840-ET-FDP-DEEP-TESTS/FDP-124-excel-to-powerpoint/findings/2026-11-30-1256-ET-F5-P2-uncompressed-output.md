Sent: 2026-11-30 12:56 ET

# F5 (P2): the .pptx is written uncompressed (STORED)

Generated 2026-11-30 12:56 ET.

**Evidence:** the W03 deck, 100 slides at the default 8 rows, is 8.84 MB (9,266,289 bytes). Every zip entry has compress_type 0. Re-zipped with deflate, the same parts are 407,384 bytes (23× smaller). python-pptx reopens the re-zipped deck with 100 slides. The size line on the page also says "100 slides · 8.84 MB".

**Fix:** pptxgenjs `write({outputType:'uint8array', compression:true})` in markdownDeck.

The same builder is probably shared by Markdown to PowerPoint and Word to PowerPoint, so check those too.
