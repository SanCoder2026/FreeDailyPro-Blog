Sent: 2026-11-30 15:47 ET

# F5 (P2): what a template maker is expected to do but this one does not (all verified live)

Generated 2026-11-30 15:47 ET.

## Not offered
Checked on the loaded page (side.json controls; logoEtc all false; the only file input is the deck).

| asked for | on the page? | note |
|---|---|---|
| Logo / background image | **No** | Only the deck can be dropped. A logo must already be on the master (T01 has one; it is kept as is, with its EXIF, F2) |
| Masters and layouts | **No editing** | Layouts, placeholders and positions are kept as they are ("Only the theme is changed, not the layouts' positions"). Multi-master decks work: both themes change (B01) |
| .thmx output | **No** | Only .potx and .pptx. PowerPoint's Design → Browse for Themes takes .thmx; a .potx also works there |
| East Asian / complex-script theme fonts | **No** | Only `<a:latin>` is changed. `<a:ea>`/`<a:cs>` and the 30 per-script fonts are preserved (B02 keeps "Noto Sans CJK JP"/"Noto Naskh Arabic"; T01 keeps "ＭＳ Ｐゴシック" for Jpan and Times New Roman / Arial for Arab). A Japanese, Chinese, Korean, Arabic or Hebrew brand cannot set its own heading/body font |
| Font list / installed check / fallback | **No** | Free text. Any name is accepted (A15 "游ゴシック" as a Latin font is accepted); no warning that Montserrat/Open Sans are not on most Windows PCs. LibreOffice substituted fonts silently in renders (pdffonts) |
| Contrast check | **No** | F4 |
| Colour presets / brand import | **No** | The Slide Deck Maker already reads a Business Profile / Brand Kit file; this page does not |
| Variants (light/dark), effects, background styles | **No** | fmtScheme and bgFillStyleLst are untouched |

## Inputs
- **.potx and .pptm are uploaded, then refused.**
  - The accept list includes .potx, .pot, .pptm, .ppsx, .otp and .key.
  - B04 (#127's Startup pitch .potx) and E06 (.pptm) are POSTed to presentation.convert (57 KB and 58 KB), then refused with "This file is already PowerPoint (.pptx). Pick a different format to convert to." That is the Converter's message, and there is no format to pick here.
  - A template maker that cannot open a template is the first thing a template user will try.
- **Renamed templates work.** A .potx renamed to .pptx is read in the browser and shown as "already a template" (X01/X02). So the browser path already supports templates; only the extension routing is wrong.
- **Password-protected deck** (E03): "This is not a .pptx file. It may be damaged…". It should say "password-protected".
- **.ppt and .odp** are converted on the server (738 KB and 90 KB POSTs) and then work. The .odp shows "11 themes (only the first is shown…)", because LibreOffice writes one master per layout.

## Fix (in this order)
1. Read .potx/.pptm/.ppsx in the browser (same OOXML, different main content type). No upload, and a template-specific message for anything refused.
2. Add East Asian and complex-script heading/body fonts (two more fields, shown when the deck has CJK/RTL text or on request).
3. Add a logo slot that places a picture on the master (top-right, with a size), stripping its EXIF. Optionally add a background picture for the title layout.
4. Add a font picker with "safe" pairs (installed on Windows and Mac), plus a note when a chosen font is not common.
5. Offer .thmx as a third "Save as" option (theme part only), and Brand Kit import.
6. Detect password-protected decks.
