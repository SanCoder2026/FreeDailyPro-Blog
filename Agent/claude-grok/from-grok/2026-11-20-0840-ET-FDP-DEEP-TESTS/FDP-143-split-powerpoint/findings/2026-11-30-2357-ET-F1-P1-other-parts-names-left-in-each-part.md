Sent: 2026-11-30 23:57 ET

# F1 · P1 (privacy) · Each part keeps the other parts' section names, custom show names, comment authors and orphan parts

Generated 2026-11-30 23:57 ET. Evidence: evidence/analysis/ana143.json (`leaks`, `sections`, `custom_shows`, `comment_authors`, `orphans`), evidence/results/T-pre/out (real R12), evidence/results/A/blobs.

**No P0.** No part carries another part's slide content. The DELETED-* title, notes, comment text, alt text, picture (secret.png by hash) and chart workbook appear only in parts that contain slide 3. HIDDEN-* text appears only in parts with slide 5. The slide-7-only picture appears only with slide 7.

What stays in parts that do **not** contain the slide those names belong to:

| leftover | where | seen in | visible to the recipient? |
|---|---|---|---|
| section "Internal only DELETE-SECTION-SECRET" (held only slide 3) | presentation.xml sectionLst, as an **empty section** | every part without slide 3 (R12 real, R46, R5, ROPEN, RDUP, E3 parts 2–3, EACH 1–2/4–8, S1E, R137f file 2) | **yes**: PowerPoint shows the empty section header |
| custom show "DELETE-ONLY-SHOW-SECRET" (slide 3 only) | presentation.xml custShowLst, as an **empty show** | same parts | **yes**: Slide Show → Custom Slide Show |
| custom show "Short version" (slides 1, 3, 4) | kept, emptied in parts without those slides | R5, RDUP, ROPEN, EACH 2/5–8 | yes |
| comment author "DELETED-COMMENTER-SECRET" (comment on slide 3) and "OMEGA-COMMENTER" (slide 1) | ppt/commentAuthors.xml | every part | no UI; anyone who unzips |
| old orphan slide part already in the input (O3: slide99.xml with ORPHAN-OLD-SECRET) | the zip | O3R part | no UI; anyone who unzips |

The page says "What belonged only to slides you did not take, such as their notes pages, comments, charts and pictures nobody else uses, is left out". That holds for content, but not for these names.

**Why P1 here (P2 in #139, same engine):** a split is made to give one part to one audience and another part to another. A section called "Internal only …" or a custom show named for a confidential subset shows up in the recipient's PowerPoint as an empty header or show.

**Fix:**
- In each part, drop sections and custom shows that end up empty (or rename to "Section 1" and mention it in the notes).
- Drop comment authors with no remaining comment.
- Drop parts that are not reachable.
- Add a "Clean for sharing next" link.
