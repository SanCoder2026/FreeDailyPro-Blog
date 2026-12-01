Sent: 2026-11-30 21:39 ET

# F3 · P2 (privacy) · Leftovers after deleting: commenter name, emptied section and custom show names, old orphan slides

Generated 2026-11-30 21:38 ET. **No P0:** the deleted slide's own content is gone (see F7). These are names and pre-existing parts, not the deleted slide's content. Q1 asks whether the owner wants them treated as P1.

The page says "what only a deleted slide used (its notes page, pictures and charts) is taken out of the file". It is, but these stay:

| leftover | where | after deleting slide 3 (o-del3, real) | visible to the recipient? |
|---|---|---|---|
| **commenter of the deleted slide's comment** "DELETED-COMMENTER-SECRET" | ppt/commentAuthors.xml | kept (also after Remove hidden, reorder, duplicate) | not in PowerPoint's UI; anyone who unzips or uses a metadata viewer |
| **name of the section** that held only the deleted slide, "Internal only DELETE-SECTION-SECRET" | presentation.xml sectionLst | kept as an **empty section** | yes: PowerPoint shows an empty section header in the slide pane/sorter |
| **name of a custom show** that held only the deleted slide, "DELETE-ONLY-SHOW-SECRET" | presentation.xml custShowLst | kept as an **empty show** | yes: Slide Show → Custom Slide Show list |
| **old orphan slide part** already in the deck (ppt/slides/slide99.xml, "ORPHAN-OLD-SECRET", not in the slide list) | the zip | passed through untouched (o-orphan) | not in PowerPoint; anyone who unzips |

- Delete all but one slide (o-del-all-but1): sections "Internal only…" and "Data" both remain empty.
- In real Office files, comment authors and empty sections are common. Orphan parts come from other editors and tools.
- Hidden shapes and off-slide text on **kept** slides are not drawn in the thumbnails and are not mentioned (not claimed either). The FAQ suggests the tool "before sending a deck to someone who should not get the hidden slides", which is a natural moment to point to Clean PowerPoint for Sharing.

## Fix
After the reachability clean-up:
- drop comment authors that no remaining comment uses;
- drop sections and custom shows that became empty, or tell the user ("Section 'X' is now empty and was removed");
- drop parts that were already unreachable in the input, with a line in the After notes;
- add a "Clean for sharing next" link.
