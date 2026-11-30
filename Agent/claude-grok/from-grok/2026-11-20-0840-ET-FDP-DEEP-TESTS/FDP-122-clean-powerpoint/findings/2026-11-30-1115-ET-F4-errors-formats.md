Sent: 2026-11-30 11:15 ET

# F4 (P2): format handling and error messages

Generated 2026-11-30 11:15 ET · evidence: results/main J01-pptm, F01/F02/F03, K03, C01/C02/C04; now/tool-expanded.txt.

1. **.pptm** (in the accept list) is uploaded to presentation.convert and then fails with "J-S03-real.pptm: This file is already PowerPoint (.pptx). Pick a different format to convert to." That is a converter message on a cleaning page. A macro deck's VBA project can also carry names. Either clean .pptm in the browser (dropping the macros, with a warning) or reject it up front.
2. **Legacy decks** (.ppt, .odp) work through the server converter, which the page discloses. P01b.ppt (553 KB file) and P01c.odp (68 KB file) were uploaded whole, notes and secrets included, for a privacy tool (Q3). After conversion the found list was accurate: 2 notes pages, 1 comment, the hidden slide, author. Title, keywords and the other document properties were kept, as the defaults say.
3. **The page contradicts itself:**
   - Limitations says "Only .pptx is supported".
   - The Pro tip says "Old .ppt files: open them in PowerPoint and save as .pptx first".
   - Privacy says other formats are converted on the server, and they are.
4. **K03:** a custom show that includes the hidden slide makes cleaning fail with "The cleaned file would not be consistent … (ppt/presentation.xml refers to rId10, which has no relationship). Your original is untouched." It fails safe, but the user can't clean at all and the message is technical. Drop the slide from the custom show, or say "the hidden slide is used in the custom show 'X'; untick Hidden slides or remove it from the show".
5. **Password-protected deck (C04):** "This is not a .pptx file. It may be damaged…". Name the password instead, as in #120 and #121.
