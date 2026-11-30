Sent: 2026-11-30 12:02 ET

# F7 (P2): formats and error messages

Generated 2026-11-30 12:02 ET · evidence: results/main F1–F3, C01/C02/C04, E1–E3; now/tool-expanded.txt.

1. **.pptm:** uploaded to presentation.convert (58,661-byte POST), then "J-S03-real.pptm: This file is already PowerPoint (.pptx). Pick a different format to convert to." This is the same converter message seen in #122.
2. **.ppt and .odp:** S04.ppt (705,952-byte POST) and S05.odp were converted on the server, then compressed, which the page discloses. The Pro tip still says "Old .ppt files: open them in PowerPoint and save as .pptx first", while Limitations/Privacy say other formats are converted. The tip contradicts the page.
3. **Password-protected deck (C04):** "This is not a .pptx file. It may be damaged…", the same as for empty (C01) and truncated (C02) files. Say "password-protected" instead.
4. **Target-size input:**
   - "abc" and "0.5 KB" disable Compress, with the hint "Enter a size such as 10 (MB) or 800 with KB selected."
   - "10,5" works as 10.5 MB.
   - A target that can be met returns the right level (B01 under 10 MB → 7.14 MB; G07 under 200 KB → 186.4 KB).
5. **No pictures:**
   - S08 and M05 show "No JPEG or PNG pictures were found, so there is nothing here this tool can shrink." Compress stays disabled until a removal is ticked.
   - Removing unused layouts alone shrank M05 by 53 %, and said so.
