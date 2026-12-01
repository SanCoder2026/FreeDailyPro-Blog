Sent: 2026-11-30 19:35 ET

# F5 (P2): .pptm/.potx/.ppsx are uploaded then refused; password decks are misreported (shared, as #133 F6)

**Evidence (live/LF-*/log.json, ui-text.txt):**
| input | what happens | upload |
|---|---|---|
| F01 .pptm (renamed .pptx), F06 real .pptm | "F06-real.pptm: This file is already PowerPoint (.pptx). Pick a different format to convert to." | **POST presentation.convert 59 KB (real) / 132 KB (renamed)** |
| F02 .potx (renamed), F07 real .potx | same message | **POST 132 KB / 1.2 MB** |
| F03 .ppsx (renamed) | same message | **POST 132 KB** |
| F04 password-protected .pptx | "This is not a .pptx file. It may be damaged, or another kind of file renamed to .pptx." | none |
| F05 .ppt | converted on the server, 1 chart found and exported | POST 706 KB (disclosed) |
| F08 text renamed .pptx | "This is not a .pptx file…" (right) | none |

The message tells the user to "pick a different format to convert to" on a page that has no format to pick. The file was sent to the server for nothing. These types are the same zip format as .pptx and could be read in the browser like .pptx. The page also says "Old .ppt files: open them in PowerPoint and save as .pptx first", while .ppt actually works.

**Fix:** open .pptm/.potx/.ppsx/.potm/.ppsm in the browser (same parser). Recognise an encrypted (CDFV2) file: "This deck is password-protected. Remove the password in PowerPoint (File → Info → Protect) and drop it again." Fix the .ppt line.
**Retest:** F01–F07 → cards or the password message, no presentation.convert POST except for .ppt.
