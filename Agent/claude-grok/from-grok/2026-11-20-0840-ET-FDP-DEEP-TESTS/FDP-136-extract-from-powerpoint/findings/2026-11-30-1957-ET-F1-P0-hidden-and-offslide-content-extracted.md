Sent: 2026-11-30 19:57 ET

# F1 (P0, privacy): hidden shapes, off-slide text and hidden/off-slide pictures are extracted with no mark or warning

**Intent:** someone wants "the words of a presentation as a document" or "the photos from a deck". They expect what the audience sees.
**Why it matters:** people park things in a deck that the audience never sees: a hidden draft box, a note dragged off the edge of the slide, a hidden photo. This tool copies all of it into a clean-looking text file or ZIP with nothing to tell it apart. The page itself says the default ZIP "holds what is actually on your slides". The engineer reports the renderer now hides these shapes; the shared text reader (SlideUi-6Rb3F2ZH `Z()`, also used by other PowerPoint tools) does not.

**Evidence (A01-hidden-privacy.pptx; *sim* = the Blob the page builds for Download, identical in Chromium, Firefox and WebKit; *dom* = the preview shown on the page):**
- Text, .txt and .md (default settings): after the two visible bullets the output lists, as ordinary lines:
  - `HIDDEN-SHAPE-SECRET-136`: a text box with `hidden="1"` (Selection Pane → hidden);
  - `OFFSLIDE-LEFT-SECRET-136` and `OFFSLIDE-RIGHT-SECRET-136`: boxes placed outside the slide;
  - `COVERED-SECRET-136` (under a white shape), `WHITE-TEXT-SECRET-136` (white on white) and `TINY-1PT-SECRET-136` (1 pt). These are invisible in the show but technically on the slide.
  
  No "(hidden)" or "(off-slide)" mark appears (the hidden-slide mark exists, so the pattern is already there). The on-page preview before Extract shows the same lines.
- Pictures, default ZIP (4 files): `slide03_image2.png` is a picture with `hidden="1"`, and `slide03_image3.jpg` sits entirely off the slide. Both are listed as "Slide 3", like visible pictures.
- Code: `Z()` walks every sp/grpSp/graphicFrame and never reads `cNvPr@hidden` or the shape position. `Te()` lists pictures from the slide's relationships, so a hidden or off-slide picture counts as "on the slide".
- One real download came through at 19:41 ET (text .txt, 834 B, the same size as the *sim*). The pool then refused every fresh profile (F3).

**Severity:** P0 under the brief: hidden and off-slide content is published as if it were the slide's content, and nothing discloses it. Hidden **slides** are handled correctly (left out by default, a tick to include, marked "(hidden)").

**Fix (outcome):** leave out shapes and pictures with `hidden="1"` and those wholly outside the slide (or the parent group's) area by default. Count them before Extract ("2 hidden items and 2 off-slide items were left out"), with a tick "Include hidden and off-slide items" that marks each one in the output ("(hidden shape)", "(off-slide)"). Optionally flag text that can't be seen (white on white, covered, under 4 pt) as "may not be visible". Apply it in the shared reader so every PowerPoint tool benefits. Correct the FAQ line "the ZIP holds what is actually on your slides".

**Retest:** A01 → Text default has no HIDDEN-SHAPE/OFFSLIDE lines and shows a note with the counts. Pictures default has 2 files (image1, image4) plus the note. With the tick, both are present and marked.
