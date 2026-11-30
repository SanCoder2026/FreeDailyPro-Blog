Sent: 2026-11-30 09:54 ET

# F1 (P0, live) Author and document data leak into every output, without disclosure

Generated 2026-11-30 09:54 ET.

**Intent:** a person converting a deck to PDF to send outside expects a clean PDF. **Why it matters:** the page promises privacy ("Files never stored", "not read") but says nothing about what is carried inside the result; the owner rule makes undisclosed author or notes data P0.

Evidence (P01-privacy.pptx with SECRET-* canaries; analysis/outputs.json and outputs.md):
- **PDF (every route, server file AND the badged Download):** PDF Info + XMP carry `Title SECRET-DOCTITLE`, `Author SECRET-AUTHOR`, `Subject SECRET-SUBJECT`, `Keywords SECRET-KEYWORDS` (exiftool on live/main/out/P01-pptx-pdf-P01-privacy.pdf; same in all 9 P01/P01b/P01c PDFs). Producer reveals `LibreOffice 25.2.3.2 (X86_64)`.
- PDF is otherwise good: speaker notes, comments, the hidden slide 3 and hidden shapes are NOT in the PDF text (only the white-on-white text, which is on the slide).
- **.pptx / .odp / .ppt outputs:** keep every canary: core props (title, subject, author, keywords, category, comments), speaker notes (2 notesSlides), review comments and comment author, the hidden slide (still hidden), hidden and off-slide shapes, and photo EXIF incl. **GPS 40°44'55.74"N**, Artist, Make/Model.
- Nothing on the page or in the FAQ mentions this. "Clean PowerPoint for Sharing" is linked as a related tool but not suggested at the moment of download.

Fix (placement, no new paid feature needed):
1. PDF: clear Title/Author/Subject/Keywords (LibreOffice PDF export filter, or post-process) unless the user ticks "Keep document properties".
2. Editable targets: one line above Download: "Notes, comments, author name and photo location data stay in the file. Use Clean PowerPoint for Sharing first if you send it outside." plus an optional "Remove notes, comments and properties" switch.
3. FAQ "Is my presentation uploaded?" → add "What stays inside the converted file?".
