Sent: 2026-11-30 16:56 ET

# F6 (P2): the cover title comes from the document properties, double-escaped

Generated 2026-11-30 16:56 ET. Case B05 (identical on 5 engines).

- When the .docx has no Title-style paragraph, the cover slide uses `dc:title` from docProps/core.xml (File → Info → Title), before the file name.
- That property is often stale: documents made from a template or an older report keep its title. B05's property `R&D <Q3> "Plan" & SECRET-OLD-TEMPLATE-TITLE-131` becomes the cover title.
- It is read with a regex and never decoded, then escaped again: the slide shows **`R&amp;D &lt;Q3&gt; "Plan" &amp; SECRET-OLD-TEMPLATE-TITLE-131`** (the XML holds `R&amp;amp;D`). analysis/key-slides.png.
- It is visible as the first outline line, so the user can catch it, but nothing says where it came from.
- Other properties (author, last modified by, comments, keywords, subject, category) are **not** copied: the output's core.xml has empty creator/lastModifiedBy/subject (good).

## Fix
- Decode XML entities when reading dc:title (use the XML parser already loaded).
- Prefer the first Heading 1 / file name over dc:title, or show "Title taken from the document properties" in the notes.
- Retest: test-cases T6.
