Sent: 2026-11-30 22:41 ET

# F2 · P1 · "Repaired" files that LibreOffice cannot open (dangling custom-show entries)

Generated 2026-11-30 22:41 ET. Evidence: evidence/results/B-firefox/out/C06-…-repaired.pptx and C01-…-repaired.pptx (real), A-chromium blobs C01/C06 (*sim*), evidence/analysis/ana141.json (`loPages` null), evidence/analysis/lo-check.txt.

## Seen
- **C06** (slide 4's part missing): LibreOffice opens the **damaged input** (7 pages). After repair: "Repaired file: 15 slides kept." + "The repaired file still has problems: ppt/presentation.xml refers to rId11, which has no relationship. It may still need repair when PowerPoint opens it." The output **fails in LibreOffice 25.2** ("Unspecified Application Error"). The repair made the file worse for LibreOffice.
- **C01** (truncated): 3 slides recovered; the output also fails in LibreOffice.
- Cause, verified: the custom show "Short version" still lists `<p:sld r:id="rId11"/>` (C06) / rIds of slides 4–8 (C01) after those slides' links were removed. Deleting the dangling `<p:sld>` entries makes both files open (c06fix/c01fix in lo-check.txt).
- Both real downloads were **charged**.
- Claims on the page: "writes a new, valid .pptx"; FAQ "It is checked by the site's own consistency checks and by LibreOffice."

## Fix
When a slide link is removed, prune it from custom shows (drop an empty show and say so) and from sections; then re-run the consistency check. If problems remain, say so before Download and don't count the use (Q2).
