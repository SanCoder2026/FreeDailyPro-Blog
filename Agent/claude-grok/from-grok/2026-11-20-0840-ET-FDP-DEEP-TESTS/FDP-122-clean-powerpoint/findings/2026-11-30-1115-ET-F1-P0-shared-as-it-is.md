Sent: 2026-11-30 11:15 ET

# F1 (P0): "The file can be shared as it is" on a deck full of private data

Generated 2026-11-30 11:15 ET · live on Chromium, Firefox, WebKit, iPhone 13 (WebKit) and Pixel 7 · evidence: results/main K02-nothing-found (+ shot), results/eng-*/E-K02, analysis/scan-main.json (K02 source facts), testfiles/K02-nothing-the-tool-scans.pptx.

## Intent
Someone about to send a deck to a client drops it here to check that nothing private goes with it. A green light from a "Clean PowerPoint for Sharing" tool is what they act on.

## What happens
K02 has none of the seven kinds the tool looks for: notes, comments, hidden slides, author/company, preview picture, title/keywords and custom properties. It does carry all of the following:

| hiding place | canary in K02 |
|---|---|
| Photo EXIF | GPS 40°44'55.74"N 73°59'7.54"W, camera "SECRET-EXIF-MODEL", artist "SECRET-EXIF-ARTIST" |
| Embedded Excel object | name "SECRET-OLE-FILENAME-122.xlsx", workbook cell "SECRET-OLE-DATA-122", workbook author "SECRET-OLE-AUTHOR-122" |
| Chart workbook | hidden cell Z99 "SECRET-CHART-WB-122" |
| customXml (SharePoint-style) | "SECRET-CUSTOMXML-122 jane.doe@corp.example" |
| Link target | file:///C:/Users/SECRET-USERNAME-122/Payroll.xlsx; https://intranet.example/SECRET-URL-122 |
| Link tooltip | "SECRET-TOOLTIP-122" |
| Printer settings | "SECRET-PRINTER-122 \\corp-print01\Floor3-HR" |
| Orphan part (not linked from anything) | ppt/orphan-backup.xml "SECRET-ORPHAN-122 old draft with salaries" |
| Selection Pane hidden shape | "SECRET-HIDDEN-SHAPE-122" |
| Off-slide shape / shape covered by another | "SECRET-OFFSLIDE-122" / "SECRET-BEHIND-122" |
| Cropped-away picture area | right half of image2.png, "SECRET-CROPPED-122 salary 98,000" (picture kept at full 800 px) |
| Unused layout | name "SECRET-LAYOUT-NAME-122", text "SECRET-LAYOUT-TEXT-122" |
| Section and custom-show names | "SECRET-SECTION-122", "SECRET-CUSTSHOW-122" |
| Tags | "SECRET-TAG-122" |
| Other properties | content status, identifier, version, HyperlinkBase, Template "SECRET-TEMPLATE-122.potx" |
| Picture alt text | "SECRET-ALT-122 Jane Doe at her home address" |

The tool's response:
- Every checklist line says "None found".
- The verdict reads: **"Nothing was found that this tool removes. The file can be shared as it is."**
- The Clean button is disabled.
- The "Not changed by this tool" box does not appear, because it only shows after cleaning. Nothing on screen warns about the photo's location, the embedded workbook or the C:\Users path.

This was the same on all five engines tested.

## Why P0
Your rule: private data survives while the tool says it is clean. "Can be shared as it is" is an explicit all-clear. A user who trusts it sends the photo location, the embedded spreadsheet with its author and data, the Windows user name and the old draft.

## Outcome wanted
1. **Stop the all-clear.** Replace it with "None of the 7 kinds this tool removes were found" plus the "Not changed by this tool" box, always shown.
2. **Scan for the rest and list it,** even where the tool can't remove it: photo GPS/camera, embedded files and their names, chart data, customXml, external links (file paths), link tooltips, printer settings, orphan parts, hidden, off-slide and covered shapes, cropped pictures, unused layouts, section and custom-show names, tags, alt text.
3. **Remove what is cheap to remove:**
   - EXIF: the site already has EXIF Remover.
   - customXml, tags, printer settings, orphan parts and unused layouts: drop parts and relationships.
   - Section and custom-show names: rename.
   - Tooltips: drop.
   - Content status, identifier, version, HyperlinkBase and Template: clear.
   - Offer to delete hidden shapes and off-slide shapes, and to apply picture crops.
