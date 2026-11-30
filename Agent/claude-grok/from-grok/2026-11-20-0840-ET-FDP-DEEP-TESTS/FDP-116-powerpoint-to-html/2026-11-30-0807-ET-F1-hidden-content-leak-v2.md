Sent: 2026-11-30 08:19 ET

Sent: 2026-11-30 08:07 ET

# FDP-116 correction v2: F1 also applies to Exact look pictures

The sent #116 package (FDP-116-powerpoint-to-html-2026-11-30.zip, 07:53 ET) is frozen. This file corrects one line of it.

**What was wrong:** REPORT "Headline" and findings/F1 said Exact look "draws the slide correctly" and that the hidden picture is "Not drawn" in Exact look.

**What is true (checked 2026-11-30 during #117):** Exact look slide pictures are drawn by the shared pptxRasterize / aiden0z renderer. That renderer **draws** shapes hidden in the Selection Pane, hidden pictures and hidden groups:
- K01 slide 1 shows "SECRET-HIDDEN-SHAPE…" and the pink "SECRET-HIDDEN-PIC" picture.
- K01 slide 4 shows "SECRET-HIDDEN-GROUP text".

Evidence: x116-K01-exact-s1-s4.png, decoded from live/fix/dom/K01-P01-exact-clean.html.

**Still correct:**
- Exact look respects picture crops and shapes that cover pictures.
- Text placed off the slide is not drawn (it is outside the picture), but it is in `alt` and the screen-reader text.
- Exact look JPEGs are re-encoded, so there is no EXIF.

**Updated F1 table rows (Exact look column):**
- Hidden text box: **drawn in the picture**, and in `alt` and screen-reader text.
- Hidden group: **drawn**, and in `alt` and screen-reader text.
- Hidden picture: **drawn**.

**Severity:** unchanged (P0). The fix now also needs the renderer to skip `cNvPr hidden="1"` (and its children). The same renderer feeds PowerPoint to Images (#117, confirmed), PowerPoint to GIF / Video (#115, likely; rerun row added) and the PowerPoint to PDF raster path.
