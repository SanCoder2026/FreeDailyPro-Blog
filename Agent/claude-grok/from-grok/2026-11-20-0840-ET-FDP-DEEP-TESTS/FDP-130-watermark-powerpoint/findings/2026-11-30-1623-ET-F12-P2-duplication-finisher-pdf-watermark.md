Sent: 2026-11-30 16:24 ET

# F12 (P2): duplication with Presentation Finisher and Add Watermark to PDF

Generated 2026-11-30 16:23 ET.

| | Add Watermark to PowerPoint (this) | Presentation Finisher (Premium) | Add Watermark to PDF (#97) |
|---|---|---|---|
| Code | pptxWatermark | imports the same pptxWatermark (now/js PresentationStudio bundle, #128) | PdfWatermark (pdf-lib) |
| Text | yes, 15 fonts, colour, bold, size/fit | text only (80 chars), "placed behind the content" | yes |
| Picture | PNG/JPEG | no | PNG/JPEG/WebP/GIF/SVG |
| Positions | centre + 6 | centre | centre + 4 corners + **Tiled** |
| Layer | behind / on top | behind only | behind / on top |
| Several files | no | no | **yes (up to 5 on the trial, one ZIP)** |
| Remove | yes (F2) | no | no |
| Video / blog | none | – | video + 2 posts |

- **Overlap is healthy:** Finisher is the one-pass bundle, this is the full-control tool, PDF watermark is the same job for PDFs.
- **Gaps:** this tool lacks tiling, several files and more picture formats that its PDF sibling has. Finisher's watermark is behind-only, so on full-picture slides (F4) Premium users get an invisible mark.
- **No cross-links:** this page links neither Finisher nor PDF watermark; PDF watermark does not link this; "PowerPoint to PDF" is linked but not "then watermark the PDF".
- Finisher shares F1 (control characters) through the same function (likely; not run live).

## Fix
- Bring Tiled and several-files over from PDF watermark; accept WebP/GIF (re-encode to PNG).
- Give Finisher "On top" as an option (or auto-switch on full-picture slides).
- Cross-link: "Watermarking the PDF instead? Add Watermark to PDF" and "Doing size, numbers and clean-up too? Presentation Finisher".
- See Q4.
