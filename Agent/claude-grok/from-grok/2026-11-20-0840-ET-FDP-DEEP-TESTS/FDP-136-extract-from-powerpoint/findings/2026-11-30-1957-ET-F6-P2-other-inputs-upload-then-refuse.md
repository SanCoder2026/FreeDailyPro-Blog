Sent: 2026-11-30 19:57 ET

# F6 (P2): .pptm/.potx/.ppsx uploaded then refused; password deck misreported (shared, as #133 F6 / #135 F5)

| input | message | upload |
|---|---|---|
| F01 .pptm, F02 .potx, F03 .ppsx (renamed .pptx) | "This file is already PowerPoint (.pptx). Pick a different format to convert to." | POST presentation.convert 132 KB each |
| F06 real .pptm, F07 real .potx | same | 59 KB / 1.2 MB |
| F04 password .pptx | "This is not a .pptx file. It may be damaged, or another kind of file renamed to .pptx." | none |
| F05 .ppt | converted on the server; 6 slides read | 706 KB (disclosed) |
| F08 text renamed .pptx | "This is not a .pptx file…" (right) | none |

The page also says "Old .ppt files: open them in PowerPoint and save as .pptx first", but .ppt works. Fix as in #135 F5: read the zip-based types in the browser, give a password message, and correct the .ppt line.
