Sent: 2026-11-30 18:28 ET

# F1 (P0, live, *sim*): "Change the slide size" moves text parked off the slide onto the visible slide, and the report says the opposite

Generated 2026-11-30 18:28 ET. Same pptxResize module as Resize Slides (#128 F1). The bundled module is byte-identical to #128's except for the source-map line (now/js/pptxResize-D1MlDrt_.js), and the bug is the same.

## What happens
Step 1 always uses Fit with text scaling. Shapes someone parked above, below or beside the slide so they would not show (speaker crib text, old figures, "SECRET" notes, layout leftovers) are scaled toward the centre and land **on** the new slide.

| case | input → size | moved onto the slide (LibreOffice render shows them) | report line |
|---|---|---|---|
| A01 | R02 16:9 → 4:3 | SECRET-OFF-ABOVE-128, SECRET-OFF-BELOW-128 (slide 1), SECRET-LAYOUT-OFF-128 (layout → every slide using it) | "3 shapes now reach outside the slide; look through the preview." |
| A02 | R03 4:3 → 16:9 | SECRET-OFF-LEFT43-128, SECRET-OFF-RIGHT43-128 | "2 shapes now reach outside the slide" |
| A03 | R02 16:9 → A4 | the same 3 as A01 | same |
| C02 | P01 → 4:3 **with every Clean option and Strong compression** | SECRET-OFFSLIDE (hidden shape, now on the slide area) | "1 shape now reach outside the slide" |
| G03 | K01 + recipe with all six steps | SECRET-OFFSLIDE-122 | "1 shape now reach outside the slide" |

- Evidence: analysis/ana-main.json ("exposed"), analysis/render/main_A01-…-1.jpg (SECRET-OFF-ABOVE/BELOW printed on the slide), live/dom/R02-4x3-after-1 (the page's own After preview shows them too).
- The report tells the user the shapes are **outside** the slide, when they have just been moved **inside**. "Clean for sharing" does not look at off-slide shapes, so ticking every step does not help.
- This is P0 because the step is offered as the first step of "get a finished deck ready to send", and the text that comes out was meant never to be seen.

## Fix (same as #128 F1)
- Keep a shape that was wholly off the slide wholly off the new slide: scale its offset from the nearest edge, not from the centre.
- Or list the shapes that start off the slide before the run ("3 shapes sit outside the slide: keep off / delete / bring in"), and default to keep off.
- Fix the report: name each shape that was off the slide and is now on it, and fix the grammar ("1 shape now reaches").
- Add a test with R02/R03 to the shared module, so Resize Slides and the Finisher are fixed together.
