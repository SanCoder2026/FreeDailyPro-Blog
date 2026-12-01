Sent: 2026-11-30 19:08 ET

# F7: what Presentation Maker is, which engines it shares, and the known-issue retest

Generated 2026-11-30 19:07 ET. Code from the live site (evidence/page/js), diffed with the #124–#133 bundles; every result below is live unless marked *code*.

## What it does
Three steps:
1. title, subtitle, presenter, layout (Clean/Band/Sidebar), look (Clean/Dark/Corporate/Warm/Minimal/Your brand: colour, dark background, heading and body font from 19 names), brand palette import (FreeDailyPro Business Profile / Brand Kit JSON), footer, slide numbers;
2. up to 60 slides of 8 kinds (bullets with 3 levels, two columns, big statement + attribution, section divider, picture and text with alt text and side, key numbers ≤ 4, chart from CSV: columns/bars/line/pie, ≤ 24 categories, ≤ 6 series, ≤ 8 slices; closing), speaker notes on every slide, move up/down, delete;
3. live preview (thumbnails + large slide), warnings, Download / Save to Google Drive / Save to my cloud storage.

There is **no import** of Markdown, Word, Excel, outlines or existing decks. The only file inputs are a picture per slide, a CSV/TSV per chart and the palette JSON (verified in the UI: accept lists `image/*`, `.csv,.tsv,.txt,text/csv`, `.json`). The step-2 hint links Markdown to PowerPoint and Excel to PowerPoint.

## Shared engines
| module | shared with | note |
|---|---|---|
| deckTemplates (builder, starters, chart parser) | #127 PowerPoint Templates (deckTemplates-CEgxj0NL, same code apart from renamed variables) | **new since #127:** a sanitizer removes XML-illegal control characters (U+0000–U+0008, U+000B, U+000C, U+000E–U+001F, U+FEFF, U+FFFE/FFFF) and maps U+2028/2029 to line breaks, on all input. DEFLATE compression |
| markdownDeck (text fitting only: font shrink, line estimate) | #124 Excel, #126 Markdown, #131 Word to PowerPoint | identical logic (new hash). Their uncompressed/control-character issues are in their **own** writer, which this app does not use |
| browser-DaCT5VyW + imageInfo (pictures) | #125 Images to PowerPoint, #132 Photo Slideshow Maker | **byte-identical**: GPS kept (F1), WebP sideways (F5) |
| SlideLook (themes), pptxgenjs, pptxEdit (post-fix), csvParse | Markdown/Word/Excel to PowerPoint, Template & Theme Maker | |
| usage gate, cloud save, cap dialog | all Premium apps | F2 |

## Known shared issues: retest
| issue (from) | result here | evidence |
|---|---|---|
| Control characters in the XML (#124/#126/#131, #130 F1, #132 F3, #133 F3) | **PASS**: C01 puts U+0001…U+001F, U+FEFF, U+FFFF, U+2028, ESC sequences into title, subtitle, presenter, footer, bullets, notes, columns, statement, figures, alt text and CSV labels. Output: 0 control characters, all XML well-formed, python-pptx and LibreOffice open it (Chromium, Firefox, WebKit) | ana-main.json, ana-engines.json, render C01 |
| Uncompressed .pptx (#124/#126/#131) | **PASS**: 0 stored entries with content in 83 decks (DEFLATE); e.g. 9-slide starter 43 KB | ana-*.json "stored 0" |
| Unsafe links made clickable, javascript: via ")" (#126) | **PASS / N/A**: text is never turned into links. L01 (Markdown links, javascript:/vbscript:/file:/// URLs, raw URLs, `<a href>`) gives 0 hlinkClick and 0 external relationships; the text shows literally | ana L01 |
| Word hidden text, tracked changes, cover title from properties (#131) | **N/A**: no Word import (verified, see above) | ui-map.json |
| EXIF/GPS in images (#125/#132) | **FAIL**: kept when the picture is not re-saved (F1) | F1 |
| Alt text from file names (#125/#132 F1) | **PASS**: a blank alt field gives `descr=""` plus the warning "Slide 2: the picture has no alt text…"; file names (Holiday_Paris_SECRET-NAME, 東京_夜景 🚀, IMG_…passport) never appear in the deck | P05, P14 |
| WebP orientation (#132 F2) | **FAIL**: sideways (F5) | F5 |
| CJK East Asian font slot (#132 F7) | renders in LibreOffice; `a:ea` = Latin font (P3) | R03 |
| Formula injection through chart data | **PASS**: "=HYPERLINK(…)", "+cmd|…", "@SUM" stay text (shared strings, no `<f>`) in the embedded workbook; chart and notes show them literally | CH05 |
| Uploads | **PASS**: no content leaves the tab. Largest POST 437 B (page-view counters); the usage log carries no content | result.json posts |

## Quality, PASS items
- 83 of 83 decks open in LibreOffice and python-pptx (lo-open-all.txt). Real title/body placeholders; notes on every slide.
- Chart slides are native charts with an editable workbook. **The chart data is also written into the speaker notes** ("Chart data: Chart. Revenue: Q1 120, …"), which is a good accessibility touch. Semicolon CSVs with decimal commas are read correctly (1,5 → 1.5).
- Warnings in the preview: no title, no points, long list/statement/column, no alt text, no picture, no chart data.
- Palette import: right errors for bad JSON, newer version, another app, no colours. A name holding `<img onerror>` is shown as text (escaped). The palette's address and tax ID are **not** written into the deck (B01).
- `?template=` with an unknown, `<script>` or `__proto__` value is ignored (empty form).
- Speed: the preview is rebuilt in ≈ 0.6 s after each edit; 61 slides in 3.7 s.
