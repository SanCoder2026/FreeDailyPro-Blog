Sent: 2026-11-30 21:39 ET

# F7 · Map and PASSes

Generated 2026-11-30 21:38 ET.

## Engine (pptxSlides `ue`)
1. Read the slide list. For each requested slide number: first use → keep; a repeat → copy (pptxEdit copy graph; comments dropped; creationId randomised).
2. Rewrite sldIdLst.
3. Sections:
   - order changed or copies made → **drop the section list**;
   - otherwise → remove deleted slide IDs from the sections.
4. Custom shows: remove deleted slides.
5. presProps: sldRg → sldAll (always).
6. Kept slides' links to deleted slides: the rel is removed and the hlinkClick is stripped. If an unusual reference remains, stop with "Nothing was changed".
7. If slide 1 changed, drop docProps/thumbnail.
8. Remove every part that was reachable before and isn't now. Rebuild app.xml (Slides, Notes, HiddenSlides, title list).
9. Consistency check (missing content types, rels without parts…). If anything new is wrong, stop with "Your original is untouched".
10. Check that the slide count equals the requested count.

## PASS (evidence/analysis/ana139.json)
- **Deleted content gone** (o-del3 real and sim; Firefox real): DELETED-TITLE, notes, unique picture (by hash), chart + embedded workbook (searched inside the xlsx), alt text, comment part. o-rmhidden: hidden slide title/body/notes gone.
- Order exact in every case; drag works in Chromium/Firefox/WebKit.
- 0 XML errors, 0 orphans created, 0 dangling rels, 0 missing content types, 0 overrides for missing parts, 0 duplicate slide IDs, in all outputs.
- Slide-jump links follow kept slides. Links to the deleted slide keep their text without the link (as documented).
- Duplicates: notes copied, chart + workbook copied (3 charts / 3 workbooks in o-dup4), picture shared, comments not copied (as documented), creationIds unique (S01).
- app.xml: deleted title removed from the title list; `R&D <team> "q"` escaped.
- Thumbnail dropped only when slide 1 changes, with a note.
- Last-slide guard; "No changes yet" disables Make; Undo all restores.
- 300-slide deck: cards in about 2 s; 299-slide output in about 25 s end to end; LibreOffice 299 pages.
- All outputs open in python-pptx and LibreOffice (page counts = visible slides).
- **No upload of .pptx:** largest POST 435 B; usage.log carries no file bytes. Nothing stored; reload clears; IndexedDB empty.
- 7 real downloads byte-identical to their *sim*; Firefox/WebKit identical to Chromium.
- Share, Quick Buy (Day → email dialog; Monthly → Stripe checkout, stopped) and the Drive gate.

## Not tested
Desktop PowerPoint opening and repair prompts (rerun row); touch drag on a real device (rerun row); modern (threaded) comments.
