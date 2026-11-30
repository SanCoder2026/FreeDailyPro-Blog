Sent: 2026-11-30 10:40 ET

# F7 (PASS, no P0): real fields, edits stay in the number box, and private content is unchanged

Generated 2026-11-30 10:40 ET · *sim*: the output .pptx was captured from the Blob the page builds before the gated Download, because the pool was 0. Evidence: analysis/inspect-main.json, render.json, render/*, results/*/blobs.

**Real field.** Each number is a PowerPoint slide-number field, `<a:fld type="slidenum">`, in a `p:ph type="sldNum"` placeholder that reuses the layout's idx. It is not static text.
- Reversing the slide order in the output, rendered in LibreOffice, gives 1, 2, 3… in the new order, so the numbers follow the slides.
- "Slide " and " / N" are plain runs around the field.

**Formats and positions.**

| case | settings | result |
|---|---|---|
| A1 | defaults | 1…8 |
| A2 | "Slide N", start 0, title slide bare | "Slide 1"… on slides 2–8, firstSlideNum=0 |
| A3 | "N / M", 24 pt, red, top right, start 5 | as set |
| A4 | 4:3 deck, bottom left | as set |
| A5 | portrait, 24 pt | as set |
| A9 | 120 slides, start 9990 | as set |

Every box sits inside the slide. Roman numerals are not offered.

**Hidden slides** stay hidden (`show="0"` kept). They are numbered in place, which matches PowerPoint.

**Fidelity.** Comparing renders of source and output, the only differences on every slide are inside the number box.

**Files PowerPoint tools can open.** python-pptx opens every output and all XML parses. LibreOffice converted every one of the 13 outputs rendered (analysis/render.json and A9). Opening in desktop PowerPoint is a rerun row.

**Privacy.** For N01 these are byte-identical to the source:
- speaker notes, the legacy comment and comment author;
- docProps/core.xml (author, last-modified-by, comments, keywords; there is no new lastModifiedBy);
- the custom property;
- the hidden shape, the EXIF photo and the hidden slide.

The same holds for P01. Nothing new is exposed, and the output carries no "FreeDailyPro" mark.

**Notes.**
- docProps/app.xml is refreshed: slide, notes and hidden-slide counts, plus the list of slide titles (TitlesOfParts), including the hidden slide's title. PowerPoint writes the same on every save, and the titles are already in the file, so it is not a leak.
- The zip gains empty folder entries (docProps/, ppt/, ppt/slides/), the same as #120.

**Remove.** Removing numbers from the tool's own output gives slides byte-identical to the original. Remove on a deck without numbers says "No slide numbers were found on the slides."

**Engines.** Chromium, Firefox, WebKit, iPhone 13 and Pixel 7 produce identical file contents; only zip timestamps differ.

**Uploads.**
- A .pptx is never uploaded.
- .ppt and .odp files are posted whole (base64) to presentation.convert. The page discloses this.
- Telemetry (insight.hit, funnel.hit) carries no file data.
