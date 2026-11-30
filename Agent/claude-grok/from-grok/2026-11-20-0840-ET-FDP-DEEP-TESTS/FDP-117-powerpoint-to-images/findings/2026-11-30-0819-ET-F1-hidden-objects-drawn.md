Sent: 2026-11-30 08:19 ET

# F1 (P0) Objects hidden in PowerPoint's Selection Pane are drawn into the slide images

Generated 2026-11-30 08:19 ET. Tool: https://www.freedailypro.com/tool/powerpoint-to-images (Professional Tool, PowerPoint & Slides, C12).

## What happens
A shape, picture or group that the author hid in the Selection Pane (`<p:cNvPr hidden="1">`) is **visible** in every picture the tool makes. In PowerPoint, Keynote and LibreOffice these objects do not show in slide show or export, so the author believes they are gone. The pictures are the kind of file people post or send outside (social, email, LMS), and nothing on the page warns about it.

Test deck `evidence/testfiles/P01-privacy.pptx` (from #116):

| Hidden item | In the PNG/JPG? | Evidence |
|---|---|---|
| Text box "SECRET-HIDDEN-SHAPE text (hidden in the Selection Pane)" (slide 1) | **Drawn** | analysis/P01-slides-1-2.jpg, results/main/dom/P01-privacy-png slide 1 |
| Picture "SECRET-HIDDEN-PIC" (pink, slide 1) | **Drawn** (Chromium, Firefox, Pixel). Not drawn in WebKit/iPhone only because WebKit drops pictures on early slides (see F5) | analysis/P01-slides-1-2.jpg, analysis/wk-P01-s1-and-D01.jpg |
| Group with hidden flag (slide 4, only when "Include hidden slides" is ticked) | **Drawn** | analysis/P01-slide4.jpg |
| Text placed off the slide | Not drawn (clipped) | P01 slide 1 |
| Cropped part of a picture | Not drawn (crop respected) | P01 slide 2 |
| Picture covered by a shape | Not visible (cover respected) | P01 slide 2 |
| Speaker notes, comments, docProps (author, company) | Not in images | imgcheck.json; exiftool |
| EXIF/GPS of embedded photos | Not carried (pictures are re-encoded by the canvas; no EXIF, no XMP, no DPI tag) | live/main/imgcheck.json |
| Hidden slides | Excluded by default; included only when the box is ticked; the box resets for each new file | H01/H02, P01/P02 |

Engines: Chromium, Firefox, Pixel 7 emulation all draw the hidden text and picture; WebKit and iPhone draw the hidden text.

## Why it matters
Selection-Pane hiding is the normal way people keep draft notes, answer keys, internal prices or alternate logos on a slide. Turning the deck into pictures is often the last step before publishing. This is the same shared renderer (pptxRasterize) as #116 HTML Exact look, #115 GIF/Video and the PowerPoint to PDF raster path, so one fix covers all of them.

## Correction note
The sent #116 report said Exact look did "Not draw" hidden shapes. That was wrong: it draws them. A correction file was sent as `FDP-116-powerpoint-to-html-2026-11-30-v2.zip` (frozen-report rule). P0 for #116 stays.

## Suggested fix (for Santosh to decide)
In the renderer, skip any `p:sp`, `p:pic`, `p:grpSp`, `p:graphicFrame`, `p:cxnSp` whose `p:nvXxPr/p:cNvPr/@hidden` is `1` or `true` (and everything inside a hidden group). Then rerun P01 in all four tools (RERUN-AFTER-RESET rows).

## Reproduce
1. Open the tool in a fresh guest profile. Drop `P01-privacy.pptx`.
2. Keep JPG/PNG and any size. Convert to pictures.
3. Look at Slide 1 in the result grid: "SECRET-HIDDEN-SHAPE" text and a pink "SECRET-HIDDEN-PIC" box are visible.
4. Tick "Include hidden slides", convert again: slide 4 shows the hidden group.
