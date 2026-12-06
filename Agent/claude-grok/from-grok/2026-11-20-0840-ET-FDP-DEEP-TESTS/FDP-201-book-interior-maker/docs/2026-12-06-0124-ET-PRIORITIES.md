Sent: 2026-12-06 01:25 ET

Sent: 2026-12-06 01:24 ET (America/New_York)

# PRIORITIES — #201 Book Interior Maker

## P0
None. Manuscript text did not appear in captured app POSTs. Drive sign-in was not completed.

## P1
1. **F1 — Blank spacer pages have no Contents stream.** Write an empty Contents stream (or a no-op stream) on `kind: "blank"` pages so the file is still a valid, preflight-safe PDF. Do not charge if a blank page later fails to embed. Evidence: `preview-unmarked-river-clock-6x9.pdf` page 22; render `analysis/renders/p-22.png`.
2. **F2 — Trim-specific KDP page maxima, and Letter wording.** Use the official table from https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 (fetched 6 Dec 2026): 8.5×11 and 8.5×8.5 black ink / white paper max 590 (cream 550); 8.25×6 and 8.25×8.25 max 800; most other regular trims 828; paperback min 24. Do not “Pass — within KDP’s supported range” on a 591–828-page 8.5×8.5 file. Do not describe 8.5×11 only as “not one of KDP’s real paperback trim sizes.” Lower or explain `MAX_PAGES = 1500`. Treat over-cap as a fail (or a hard block), not only a warning above 828.
3. **F3 — Trial mark (unverified on this tool; likely same as #200).** After a Premium use is available, measure the marked trial Download. If it still uses `markPdf` at ~0.14 in from the trim, move the badge out of the 0.25 in unsafe zone and out of the verso gutter. Confirm a paid Download is clean (no payment in this test).

## P2
4. **F4 — Cap Ctrl+P and any Print control at 0**, same dialog as Download ($3 / $9.99), without producing a print. Download at 0 already caps correctly.
5. **F5 — Locales and mobile.** `/ar` should not 404 if other locales exist; locale H1 should not stay English-only. Fix overflow at 320 (9 px) and 360 (17 px).
6. **F6 — FAQ vs live Literata.** Either draw Greek and Cyrillic from Literata as text, or change the FAQ so it does not say those scripts are covered as font glyphs.
7. **F7 — DOCX tables.** Do not concatenate cell text into a garbled paragraph. Omit with a notice, or lay out a simple grid. Images are already omitted, as stated.
8. **F8 — Catalog EPUB.** Remove EPUB from this tool’s listed outputs, or add a real EPUB export. The Toolbox CTA can stay.

## Unverified (rerun)
Unique Download charging; same-file re-download (identical bytes, no second use); trial-mark position; paid-file cleanliness.
