Sent: 2026-11-30 23:57 ET

# F6 · P3 · Page, mobile, locales, names

Generated 2026-11-30 23:57 ET. Evidence: evidence/results/side (side.json, phone-360/390), evidence/matrix, evidence/results/A3/blobs/O7E.

- **Mobile:** with O1 dropped and split, scrollWidth 552 at 360 and 390 px. The culprit is the slide grid (`OL.grid grid-cols-2 sm:grid-cols-3`). Before a file: iPhone SE 329/320 (header, cross-tool).
- **Locales:** /ar 404; the other locale pages 200 with English text.
- **Content:** no blog post and no video. Split PDF has both ("split-pdf-multi-contract-client-packets", "Watch: Split PDF in Action").
- **Links:** the main area links Clean PowerPoint, Presentation Converter, PowerPoint to PDF, PowerPoint to Images and Extract from PowerPoint. Organize Slides, Merge PowerPoint and Split PDF are not linked, and none of them links here from the main area.
- **a11y (axe serious):** label-content-name-mismatch (desktop).
- **Names:** a control character in the file name stays in ZIP entry names (`O7-ctrl\x07name_&_q__slides-1-4.pptx`); Windows can't create such names. `< > " :` are replaced with `_`.
- **No "by section" mode:** the deck's sections are kept and the grid knows them, but you can't split at section boundaries (enhancement).
- Ads: placement only. The overflow is the grid, not an ad; keep ad slots reserved below the tool area.
