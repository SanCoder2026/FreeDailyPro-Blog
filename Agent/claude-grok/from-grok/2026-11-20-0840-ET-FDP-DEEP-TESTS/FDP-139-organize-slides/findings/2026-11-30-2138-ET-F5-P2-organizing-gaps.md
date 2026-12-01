Sent: 2026-11-30 21:39 ET

# F5 · P2 · Organizing gaps (verified live): no multi-select, hide/unhide or step undo; sections lost on any reorder; show range reset

Generated 2026-11-30 21:38 ET. Evidence: side.json controls (54 controls after making), case logs, ana139.json.

- **Selection:**
  - each card has only Move earlier/later, Duplicate and Delete. There is **no multi-select** (no checkboxes, Shift/Ctrl-click or range), so deleting 50 of 300 slides takes 50 clicks;
  - Split PowerPoint already parses ranges (pptxSlides `$e`: "1-3, 5"). A "Select slides: 1-3, 7" box would reuse it.
- **Hide/unhide:** none. You can only remove all hidden slides, not hide or unhide one.
- **Undo:** only "Undo all changes", with no step undo or redo.
- **Sections:**
  - dropped on **any** reorder or duplicate ("Section names were dropped because the slide order changed."), even a move within one section or a copy placed next to its source;
  - the FAQ says "PowerPoint cannot keep a list of sections that disagrees with the order of the slides". The tool could instead recompute sections (a slide joins the section of the slide before it), which is what PowerPoint itself does when you drag slides;
  - delete-only keeps sections ✓ (but empty ones stay, F3).
- **Show settings:** presProps `<p:sldRg st="2" end="4"/>` (show slides 2–4) is replaced by "All" in **every** output, including pure reorders, with no note.
- **Custom shows:** pruned correctly on delete. Copies are not added to shows (fine).
- **Touch:** drag uses HTML5 drag events only. Arrows work on phones (except the bin, F1). Touch drag was not verified on a real device (rerun row).
- **Thumbnails:**
  - close to LibreOffice;
  - hidden shapes and off-slide text are not drawn (correct for a picture), but nothing marks that a slide has them;
  - large decks draw thumbnails lazily (15 at first, 30 after scrolling halfway, of 300).

## Fix
Multi-select + range box; per-card hide/unhide; step undo; keep sections by neighbour rule; keep the show range when its slides survive, or note the reset; a small "has hidden content" badge.
