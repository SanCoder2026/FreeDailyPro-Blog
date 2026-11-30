Sent: 2026-11-30 10:40 ET

# F2 (P2): the start number and the "3 / 12" total disagree outside PowerPoint (LibreOffice checked)

Generated 2026-11-30 10:40 ET · evidence: analysis/render.json, analysis/render/* (LibreOffice 25.2 PDF).

## What happens
A start number other than 1 is stored the PowerPoint way: `firstSlideNum` on the presentation, plus a cached value in each field.

LibreOffice 25.2 ignores `firstSlideNum` and shows the slide's position:
- **A2** (start 0, title slide bare): slide 2 shows "Slide 2" instead of "Slide 1".
- **A3** (start 5, "3 / 12"): slide 1 shows "1 / 12" instead of "5 / 12". The total is static text, so the two halves contradict each other.

Google Slides and Keynote were not checked (no account or Mac); that is a rerun row.

## Outcome wanted
Add to Limitations: "Start numbers other than 1 show only in PowerPoint. LibreOffice and some other apps count from 1." If Google Slides behaves the same, mention it too. Otherwise, for decks headed to Google Slides, offer static numbers as an option.
