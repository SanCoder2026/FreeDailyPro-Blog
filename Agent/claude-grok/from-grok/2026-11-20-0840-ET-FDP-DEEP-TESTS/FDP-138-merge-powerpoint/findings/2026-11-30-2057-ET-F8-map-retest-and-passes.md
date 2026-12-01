Sent: 2026-11-30 20:58 ET

# F8 · Map of the tool and PASSes

Generated 2026-11-30 20:57 ET.

## Map
- Bundles: MergePowerPoint-Du9Iumsv (UI and merge plan), pptxEdit-Ds1a-V45 (part copy graph, renaming, ID allocation), pptxClean-D_4mDCAh, and pptxRasterize + imagesToPptx (pictures).
- Engine:
  - the first deck is the base;
  - later decks' slides, layouts, masters, themes, media, charts, embeddings, notes and video are copied under new part names;
  - master/layout IDs continue above max(2147483647, existing)+1;
  - comments and handout masters of later decks are dropped;
  - notes slides are mapped to the first deck's notes master;
  - sections are appended per file when the first deck has sections.
- UI:
  - drop zone (10 types; non-.pptx is sent to the server for conversion, which is disclosed);
  - cards with Move up/down/Remove and "Preview slides";
  - Editable slides / Merge as pictures;
  - "Use the first deck's design";
  - picture options (JPG/PNG, size, include hidden);
  - Merge N presentations;
  - After: name · slides · size · designs, notes, a slide viewer, Download / Save to Google Drive / Save to my cloud storage / Change how to merge / Merge other files.
- Limit: 10 decks ("Only the first 10 were added; up to 10 can be merged at once.").

## PASS
- Order follows the cards; Move up works (m-ba). Slide titles in order in every case.
- Slide-jump links (`ppaction://hlinksldjump`) on D1/D2 slide 2 point to the copied chart slides of the same deck.
- Charts keep their embedded workbook. The D2 video slide keeps its video and media rels. Transitions and `p:timing` are kept. Notes slides are kept with 1 notes master.
- Hidden slides keep `show="0"` (editable), and HiddenSlides in app.xml is updated (2). Cards count hidden slides.
- No duplicate IDs, dangling rels, orphans or missing content types in any editable output. python-pptx and LibreOffice open every output except F1.
- 3×300 slides: about 36 s end to end in Chromium; LibreOffice renders 900 pages.
- **.pptx is not uploaded:** the largest POST during a .pptx merge is 437 B (usage calls). Nothing is kept after reload; IndexedDB is empty.
- Firefox/WebKit outputs have the same structure as Chromium. The WebKit real download is byte-identical to its *sim*.
- Share copies the canonical link. Quick Buy Day → email dialog; Monthly → Stripe checkout (stopped there, nothing entered).

## Not tested
- Embedded fonts (the page says later decks' embedded fonts are not carried). No font-embedded test deck was built in this run.
- Desktop PowerPoint repair prompts (rerun row).
