Sent: 2026-11-30 11:15 ET

# F2 (P1): after "PowerPoint cleaned", private data survives that the report doesn't mention

Generated 2026-11-30 11:15 ET · *sim*: the cleaned .pptx was captured from the page's Blob before the gated Download, because the pool was 0. Evidence: analysis/scan-main.json, results/main K01-all7, S01-all7, S07-default, P01-all7, N01-all7.

## What happens
K01 was run with all 7 kinds ticked. The tool shows the toast "PowerPoint cleaned", and every report line is accurate. **Removed:**
- notes;
- legacy and modern comments, with both author names and the userId;
- the hidden slide and its picture;
- author, last-modified-by, company and manager;
- revisionInfo;
- thumbnail;
- title, subject, keywords, description and category;
- both custom properties, including a sensitivity-label name.

**Still in the cleaned file and not mentioned:** customXml, the OLE file name, data and author, the chart-workbook cell, link path, intranet URL and tooltip, printer settings, the orphan part, the unused layout name and text, section and custom-show names, tags, content status, identifier, version, HyperlinkBase, Template, the hidden shape, the cropped picture area and alt text.

**Disclosed in the "Not changed" box:** photo EXIF/GPS, text behind or off the slide, and chart data.

The #114 S01 deck had name and email markers in 51 places. Markers surviving the clean:
- [L14] alt text;
- [L22] the OLE workbook, embedded as Jonathan_Reed_contract.xlsx;
- [L40] slide name;
- [L41] a date field's cached text;
- [L42] tooltip;
- [L44] tag;
- [L45] printer settings, stored as UTF-16 text: "\\JONATHAN-REED-PC\HP LaserJet …" (the text scan missed it; checked by hand);
- [L46] section name;
- [L47] custom-show name;
- [L48] customXml (with an SSN);
- [L49] an orphan old slide backup (ppt/slides/_old/slide1-backup.xml);
- an orphan revisionInfo.xml.

**Removed** from S01: notes [L10], the hidden slide [L18], core properties [L30–L34], app and custom properties [L35–L38] and the comment [L43].

The "Not changed" box is the same three lines for every file. The Pro tip says it "lists what applies to your file", which isn't true.

## Outcome wanted
- Same scan list as F1.
- Make the "Not changed" box specific to the file: "This file still has: 1 photo with GPS location, 1 embedded Excel file 'Jonathan_Reed_contract.xlsx', a link to C:\Users\…".
- Delete parts that were orphans before cleaning. The FAQ promises "parts nothing points to any more are deleted", but only parts that became unlinked during cleaning are deleted.
