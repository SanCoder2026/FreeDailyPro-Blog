Sent: 2026-11-30 18:28 ET

# F7 (map + retest): what the Finisher combines, and which known shared-code issues it carries

Generated 2026-11-30 18:28 ET. From the page's own JS (evidence/page/js, fetched 2026-11-30) and live runs.

## What it combines (fixed order)
| step | module (bundle) | single tool on the site | identical to the tested single tool? |
|---|---|---|---|
| 1 Change the slide size (always Fit + scale text) | pptxResize-D1MlDrt_ | Resize Slides (#128) | yes (source-map line only) |
| 2 Add slide numbers (bottom right fields, skip first) | pptxNumbers-G-j7ihjC | Add Slide Numbers (#121) | same engine, common options |
| 3 Stamp a watermark (text, ≤ 80 chars, centre, behind) | pptxWatermark-BYTo2uIH | Add Watermark to PowerPoint (#130) | yes (source-map line only) |
| 4 Check accessibility (report only) | pptxAccessibility-CONrc4el | PowerPoint Accessibility Checker (#120) | report part only, no fixing |
| 5 Clean for sharing (notes, comments, hidden slides, author, preview picture) | pptxClean-D_4mDCAh | Clean PowerPoint (#122) | yes (source-map line only) |
| 6 Compress the pictures (Default/Medium/Strong) | pictureCodecBrowser-DGWvk6d5 | Compress PowerPoint (#123) | same codec module |
| intake of .ppt/.odp/.key… | SlideUi + /api/trpc/presentation.convert | Presentation Converter (#119) | server conversion to .pptx |
| Before/After preview | SlideUi deck preview (aiden0z renderer) | – | – |
Not included: Redact (#114), the slide builders (#124/#126/#131 markdownDeck), Word import, PDF/images/video export, Replace Fonts.

## Known issues retested
| known issue | here | evidence |
|---|---|---|
| Fit exposes off-slide content (#128 F1, P0) | **REPRODUCED – F1 (P0)** | A01–A03, C02, G03; render + preview |
| Clean leftovers (#122 F1 P0 "shared as it is", #122 F2) | **leftovers REPRODUCED – F2 (P1)**; the "shared as it is" verdict text is not in this report | B01–B07 |
| Redact leftovers (#114 F1 "Checked but not clean") | N/A – no redact step (Q4 asks whether Finisher should get one) | code map |
| Control characters in XML (#130 F1, #126/#131/#132 F3) | **REPRODUCED – F3 (P2)** in watermark text and recipe files (Chromium/WebKit/phones; Firefox's input strips them) | D01, G01, engines |
| Uncompressed slide builder (#124/#131) | N/A – no builder; every output part is deflated (only re-saved JPEGs are stored, which is normal) | ana "stored" |
| Unsafe links (#126/#131) | the Finisher adds no links; it **keeps** the deck's javascript:/vbscript:/data:/file: links through "Clean for sharing" without a word (in F2) | F01, B01 |
| EXIF in images (#130 F3, #125/#132 F1, #123 F1/F4) | **kept** unless compression re-saves the picture: default, Print, Accessibility-first and Clean keep GPS; Strong keeps GPS in the picture it can't shrink (F8) | B03–B05, D03, E01 |
| Hidden-object renderer (#117 F1 P0, #128 F4) | **NOT reproduced**: the Before/After preview does not draw hidden shapes, hidden groups or white-on-white text (Chromium and WebKit). It does show hidden slides with no "hidden" mark (P3), and WebKit thumbnails drop pictures (P2, #120 F6) | live/dom |
| Word hidden text (#131 F1) | N/A – .docx is not accepted (dropping one does nothing, F6) | I10 |
| .pptm/.potx/.ppsx uploaded then refused (#128 F3, #130 F6) | **REPRODUCED** (F6) | I07–I09 |
| Duplicate numbers on typed numbers (#121 F1) | **REPRODUCED** (F5 h) | F03 |

## What works (PASS)
- .pptx never leaves the tab (max POST 443 B telemetry across every .pptx case).
- All 37 captured decks open in LibreOffice and 35 in python-pptx; the 2 that fail are the control-character cases, and LibreOffice shows their slide 1 blank (analysis/lo-open-all.txt).
- 120 slides with five steps in 9.9 s; a 30.5 MB 9-slide photo deck → 14.4 MB in 5.6 s (Strong).
- RTL (Arabic) and CJK + emoji watermarks are written correctly and render in LibreOffice; HTML and quotes are escaped.
- Recipes: 3 built-in, save (free at 0 uses, no deck data inside), load with good errors.
- Same results on Chromium, Firefox, WebKit, iPhone 13 and Pixel 7 emulation (A01, B02, D01, D03).
