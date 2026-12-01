Sent: 2026-12-01 05:09 ET

# F3 (P2): completeness against what label buyers expect 2026-12-01 05:08 ET

Verified on the live page (the control list as a guest, `now/controls.json`) and in the code. The page's own Details say "there is no file import or mail merge" and "does not … design logos and pictures", so this is scope, honestly stated.

| expected | here |
|---|---|
| templates | 6: 5160, 5163, L7160, L7163, 5392, L7165 + own grid. Not offered: 5167 (80 return-address labels), 5161/5162/5164, 8160 by name (same layout as 5160, "and equivalents"), round, oval, CD, 2" × 4" (5163 is), file folder, ¾" dot. The Limitations say round/oval are not covered |
| CSV / mail merge | no file import. Pasted CSV in "One label per line" keeps quotes and commas, and a quoted field with a line break becomes **two labels** (dom: 3 labels from 2 CSV rows). Tabs work only in the product mode |
| font, size, bold first line, colours | none. Auto size 14 pt down to 6 pt; left or centred |
| logo / image | none (so there is no upload to leak) |
| QR codes | none on labels (Code 128 can carry a URL; one 36-character URL was refused as too narrow on 5160 and 5163) |
| rows | max 2,000 labels per PDF (stated); 5,000 pasted rows are refused with a clear message |
| units | mm and inches (no cm) |
| preview | first sheet, live, with outlines; same builder as the PDF ✔ |

The guest-list button ("Use guest names from my project") fills names from the event project.

Suggested next steps for the paid upgrade story:
- CSV import with column mapping (name, address lines);
- a return-address 80-up template;
- a bold first line;
- a small logo;
- QR codes from the site's own QR helper (already loaded on this page).
