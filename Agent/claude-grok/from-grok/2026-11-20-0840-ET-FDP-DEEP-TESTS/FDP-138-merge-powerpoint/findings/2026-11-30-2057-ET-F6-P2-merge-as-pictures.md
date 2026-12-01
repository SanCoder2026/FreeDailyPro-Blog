Sent: 2026-11-30 20:58 ET

# F6 · P2 · "Merge as pictures": notes lost, content-type overrides for missing masters, wrong format label

Generated 2026-11-30 20:57 ET. Cases m-ad-size, m-ad-pic (D1 4:3 + D4 16:9), m-ab-pic-hidden (D1+D2+D6, hidden ticked), f-F05.

- **Size mismatch is caught well:** "These decks cannot be merged as editable slides — "D4-wide-169.pptx" has slides of 13.33 x 7.5 in, but "D1-alpha.pptx" has 10 x 7.5 in…". The merge switches to pictures, and the 16:9 slide is fitted (letterboxed) into the first deck's 4:3.
- **Speaker notes:** every notes page contains only the slide number. The original notes (ALPHA-NOTES, BETA-NOTES) are gone. The page says "Text, notes, animations, links and charts cannot be edited afterwards", which reads as "not editable", not "removed". Copying the notes text onto the picture slide's notes is cheap and is what users expect.
- **[Content_Types].xml** carries Override entries for ppt/slideMasters/slideMaster2…9.xml, which do not exist (all 7 picture-mode outputs, all engines). LibreOffice and python-pptx ignore them. The Open XML spec says an Override must name an existing part, so desktop PowerPoint may ask to repair. **Not verified** (no desktop PowerPoint): rerun row. The same writer (imagesToPptx) likely serves Images to PowerPoint.
- docProps/app.xml says "On-screen Show (16:9)" on a 4:3 deck (P3).
- Title "Merged presentation", no author: fine, but differs from editable mode (F3).
- Hidden slides ticked → visible, unmarked (F3).
- Hidden shapes are not drawn (OCR) ✓. SmartArt (D6) renders as a picture ✓.
- Firefox JPGs: 451 KB vs 222 KB (Chromium) / 202 KB (WebKit) for the same 4 slides (encoder quality differs by engine; P3).

## Fix
Copy speaker notes onto each picture slide. Write only the Overrides for the parts that exist. Set PresentationFormat from the real size. Keep included hidden slides hidden.
