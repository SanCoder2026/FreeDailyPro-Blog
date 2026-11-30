Sent: 2026-11-30 08:19 ET

# F5 Rendering quality, engines and format gaps

Generated 2026-11-30 08:19 ET.

## P1 – Safari/iPhone (WebKit) loses pictures on the first slides
In Playwright WebKit (desktop Safari engine and iPhone 13 emulation), pictures and picture fills on the first one or two slides are missing; later slides are fine.
- G07 12 photos: slides 1–2 come out **completely white** (even the title text is missing), slides 3–12 are equal to Chromium.
- G02 media: slide 1 photo and slide 2 gradient missing (76% and 54% of pixels differ from Chromium).
- P01: both pictures on slide 1–2 missing (black placeholder on slide 2).
- Text-only decks (S03, G01) match Chromium (1–2% anti-alias differences).
Evidence: analysis/wk-pictures-missing.jpg, analysis/wk-P01-s2.jpg, live/wk-pics vs live/cr-pics (scripts/enginediff117.py). Looks like a decode race (pictures drawn before they load). Needs a check on a real iPhone/Mac Safari (headless WebKit may differ); the rerun row is in RERUN-AFTER-RESET.md.

## Works well
- Colours exact: PNG max error 0, JPG max error 1 on 12 theme swatches (analysis/colour-accuracy.txt).
- Sizes: 1280/1920/2560/3840 wide; height follows the slide shape: 4:3 1920×1440, A4 portrait 1920×2714, square 1280×1280, 32:9 3840×1080.
- Charts drawn; Japanese, Chinese, Korean and emoji drawn; Arabic and Hebrew shaped and in the right order (W01 sheet).
- Hidden slides excluded by default; named by real slide number (`slide-01, slide-02, slide-04`), single file `{deck}-slide-NN.ext`, zip `{deck}-slides-{jpg|png}.zip`.
- Fast: 6 slides ≈1 s; 25 slides 1.1 s; 12 4K photos 2.7 s; 87 MB/60 slides 18 s at Full HD, 51 s at 4K PNG.
- Same results in Chromium, Firefox, Pixel (≤2% pixels differ, anti-aliasing).
- No EXIF/GPS/XMP in output.

## P2 gaps
| Gap | Detail |
|---|---|
| No slide range | All slides (or all + hidden) only; for one slide you convert all |
| No WebP | Only JPG/PNG |
| No DPI | No pHYs/JFIF density (dpi None); print users get 72 dpi defaults. Option to set 150/300 dpi |
| No transparent PNG | PNG is RGBA but alpha is 255 everywhere; slide background always filled |
| JPEG quality fixed | Estimated q≈79; no quality choice; ICC profile present |
| Fonts | Georgia, Comic Sans MS and Segoe UI fall back to a serif substitute; Wingdings shows the letters "abcdef" instead of symbols (W01 sheet) |
| RTL alignment | Arabic/Hebrew lines sit at the left edge; compare with PowerPoint's right alignment for RTL paragraphs (W01 slide 3) |
| SmartArt | Picture fill drawn black; text overflows its shapes (W02-W03 sheet) |
| Big outputs | 87 MB deck → 46 MB zip at Full HD; 4K 12 photos 5.5 MB; status shows total size only after converting |
