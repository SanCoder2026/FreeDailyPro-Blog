Sent: 2026-11-30 15:47 ET

# F6 (P2): duplication and fit with PowerPoint Templates and Presentation Finisher

Generated 2026-11-30 15:47 ET.

## PowerPoint Templates (#127) output barely re-themes here
- B03 takes #127's Startup pitch (.pptx), sets Accent 1 to 7C3AED and Dark 2 to 0F172A, with Montserrat headings.
- The result: "2 colours changed. Fonts changed: headings: Montserrat… **77 colours and 59 font settings** … are fixed in the file and will not follow the new theme."
- The LibreOffice render of the 9 slides is visually unchanged (analysis/fixed-colours-before-after.jpg). The PDF still uses Carlito (Calibri) only; Montserrat is never used.
- This page says "Decks made by some other tools fix every colour". Here the "other tool" is the site's own PowerPoint Templates.
- So the natural path (pick a starter template, then brand it here) fails on its first use.
- Fix in #127, not here: write scheme colours (`<a:schemeClr val="accent1"/>`, tx1, bg1…) and theme fonts (+mj-lt/+mn-lt) instead of srgbClr/typeface. Then this tool re-brands the whole deck.

## Overlap
| tool | theme colours/fonts | .potx | slides to keep | brand import | notes |
|---|---|---|---|---|---|
| Template and Theme Maker (this) | 12 colours, Latin heading/body, name | yes | all/first/none | no | in-browser for .pptx |
| PowerPoint Templates (#127) | fixed per template; no editing | yes | n/a | no | outputs use hard-coded colours (above) |
| Presentation Finisher (Premium) | **no theme step**: its bundle imports pptxResize, pptxClean, pptxWatermark, pptxNumbers, pptxAccessibility, but not pptxTemplate | no | no | no | "start from a template" links to PowerPoint Templates |
| Slide Deck Maker | layouts, themes, brand colour, Brand Kit import | no | n/a | yes | builds new decks |

- **Not duplicates.** Theme Maker is the only tool that rewrites an existing deck's theme or saves a .potx from your own deck.
- **Missing cross-links.** This page links Converter, PDF, Images and Extract. It does not link PowerPoint Templates, Finisher, Slide Deck Maker or Clean PowerPoint. PowerPoint Templates does not link here.

## Suggestion (owner decision, Q2/Q3)
- Keep the tool.
- Add a "Brand this template" step to PowerPoint Templates that hands the chosen template to this tool (once #127 uses scheme colours).
- Add an optional "Theme" step to Presentation Finisher (recolour + fonts) as the Premium bundle.
- Link both ways.
