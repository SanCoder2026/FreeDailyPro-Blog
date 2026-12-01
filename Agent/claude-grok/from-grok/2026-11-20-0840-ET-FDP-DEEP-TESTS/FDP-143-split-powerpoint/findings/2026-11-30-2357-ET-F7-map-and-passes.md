Sent: 2026-11-30 23:57 ET

# F7 · What the tool is, and what passed

Generated 2026-11-30 23:57 ET.

**Map (code):**
- SplitPowerPoint-8ewi8sgT: modes range / every / each; the grid labels each slide "goes in file N".
- pptxSlides-Cskz9Hm0:
  - `$e` parses ranges (`,` `;` newline; `a-b`, `a–b`, `a to b`, `a-`, `-b`);
  - `Ie` plans the parts;
  - `_e` builds each part with `ue` (keep slides; prune sections/custom shows of removed slides; drop links to removed slides; reset the show range; drop the thumbnail when slide 1 is gone; reachability clean-up; slide-count check);
  - `Ae` makes a STORE ZIP.
- Names: `<name>_slides-1-3_7.pptx`, `<name>_slide-07.pptx` (padding = digits of the part count, at least 2); collisions get `-2`.

**Passed:**
- Privacy: .pptx never uploaded (largest POST ≤ 9.3 KB). No other part's slide content in any part (canaries and picture hashes).
- Validity: every part of every case (incl. 300 B01 parts) opens in python-pptx with no XML errors, broken references or duplicate IDs. Every part that can export a PDF opens in LibreOffice with the expected page count.
- Order: the slides in each part are in the expected order (titles).
- Sections keep the right slides. Notes, comments, transitions, animation timing and slide-number fields stay with their slides.
- Links: same-part links work; links to other parts are removed with the text kept.
- The thumbnail is dropped when slide 1 isn't in the part. presProps show range "2-4" → all slides.
- Real download R12 = *sim* byte for byte; Firefox parts = Chromium parts.
- Clear range errors; overlapping ranges as separate files; plan preview ("You will get N files", "File N" badges).
- Honest FAQ on size growth, links, sections, thumbnail and upload.
