Sent: 2026-11-30 20:27 ET

# F6 (P2): .pptm/.potx/.ppsx uploaded then refused; password deck misreported; .ppt line wrong (shared with #133/#135/#136)

| input | message | upload |
|---|---|---|
| F01 .pptm, F02 .potx, F03 .ppsx (renamed .pptx) | "This file is already PowerPoint (.pptx). Pick a different format to convert to." | POST 132 KB each |
| F06 real .pptm / F07 real .potx | same | 59 KB / 1.2 MB |
| F04 password .pptx | "This is not a .pptx file. It may be damaged, or another kind of file renamed to .pptx." | none |
| F05 .ppt | converted on the server (disclosed), then searched | 706 KB |
| F08 text renamed .pptx | "This is not a .pptx file…" (right) | none |

The page says "Old .ppt files: open them in PowerPoint and save as .pptx first", but .ppt works. **Fix:** read .pptm/.potx/.ppsx in the browser (same zip format) and keep the macro/template type on output. Add a "password protected" message. Correct the .ppt line.
