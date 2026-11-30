Sent: 2026-11-30 15:19 ET

# F1 (P0): Fit moves content parked off the slide onto the visible slide, without saying so

Generated 2026-11-30 15:18 ET. Evidence:
- evidence/analysis/ana-main.txt and ana-extra.txt (EXPOSED lines);
- evidence/analysis/exposure-before-after.jpg, plus the renders R02/B01/B04 and R03/B05;
- evidence/results/main/shots/B01-R02-43-fit.jpg (the tool's own After preview shows the text).

All files are *sim* blobs captured from the page. The pool is 0, so Download is gated.

**What happens**
- Presenters often "park" notes, alternate figures or answers just off the edge of a slide. That content never shows in Slide Show, PDF or print.
- Fit scales every shape uniformly and then **centres** the content. That adds a margin on two sides: top and bottom for 16:9 → 4:3, left and right for 4:3 → 16:9.
- Shapes that were just outside the old edge land **inside** that new margin, so they become visible on the slide.
- The same happens on slide layouts and masters, so a parked note on a layout appears on every slide that uses it.

| case | change | newly visible (was fully off-slide) | tool message |
|---|---|---|---|
| B01 | 16:9 → 4:3 Fit | SECRET-OFF-ABOVE-128 (now at y 0.04 in), SECRET-OFF-BELOW-128 (y 6.71 in), SECRET-LAYOUT-OFF-128 on every Blank-layout slide (y 6.79 in) | "3 shapes now sit partly or wholly outside the slide" (only the ones still outside) |
| X08 | same, text scaling off | same 3 | same |
| B04 | 16:9 → A4 portrait (custom) Fit | ABOVE, BELOW, FARBELOW (parked 2.5 in below), plus the layout note | |
| X06 | 16:9 → Letter Fit | ABOVE, BELOW, layout note | |
| X07 | 16:9 → 16:10 Fit | ABOVE, BELOW, layout note (partly) | |
| B05 | 4:3 → 16:9 Fit | SECRET-OFF-LEFT43-128 (fully, x 0.17 in), SECRET-OFF-RIGHT43-128 (partly) | |
| B02/B03/B06/B07 | Fill / Stretch | none (no centring offset) | |

The results are identical on Chromium, Firefox, WebKit, iPhone 13 and Pixel 7 (engines-identical.txt).

**Why this is P0 (the owner's rule):** hidden content is newly exposed without disclosure.
- The Fit button's hint says "Keep proportions, **everything stays on the slide**".
- The FAQ says the page "lists any shapes that now sit outside the slide". It never mentions shapes that moved *onto* the slide.
- A user who resizes a sales deck to 4:3 and presents it shows the parked text (prices, answers, internal notes) to the audience.

**Same code in Presentation Finisher (Premium)**
- PresentationStudio-SYY6S3RR.js imports the same pptxResize module and always calls it with `mode:"fit"` (code-verified in evidence/page/js).
- It was not run live: it is Premium and the trial pool is at 0. This is a rerun row.

**What stays safe**
- Shapes with hidden="1" keep the flag.
- Cropped pictures keep their crop (srcRect unchanged).
- Hidden slides stay hidden.
- Notes are not moved onto slides.
- Stretch and Fill do not expose parked content.

**Fix**
- Before scaling, classify every shape (slides, layouts, masters) as on, partly or off the old page.
- Keep fully-off shapes fully off: offset them by the margin, or anchor them to the nearest outside edge.
- Alternatively, list them by slide ("2 shapes that were outside the slide would now show on slides 1 and 3: Move them off / Keep / Delete").
- Change the Fit hint, the FAQ and the Finisher to say the same.
