Sent: 2026-11-30 21:39 ET

# F4 · P2 · Other inputs: .pptm/.potx uploaded then a wrong converter message; password deck misreported; .ppt line wrong

Generated 2026-11-30 21:38 ET. Run LF-chromium (21:09 ET), one file per case.

| file | POST to /api/trpc/presentation.convert | page result |
|---|---|---|
| F01 .pptm (renamed .pptx, 99,311 B) | **132,496 B** | "F01-types-renamed.pptm: **This file is already PowerPoint (.pptx). Pick a different format to convert to.**" |
| F02 .potx (renamed .pptx) | **132,496 B** | same message |
| F06 real .pptm | **58,659 B** | same message |
| F07 real .potx | **1,246,435 B** | same message |
| F05 .ppt (529,408 B) | **705,952 B** | converted; 6 slides; organized and made (5 slides) ✓ |
| F04 password .pptx | none | "This is not a .pptx file. It may be damaged, or another kind of file renamed to .pptx." (wrong reason) |
| F08 text renamed .pptx | none | same (right) |

- The upload of non-.pptx files is disclosed on the page. But .pptm/.potx are sent and then refused with a **message from the Presentation Converter** ("Pick a different format to convert to"), which makes no sense here. The message appeared only after about 2 minutes in the harness (it waits for the conversion reply).
- These are zip packages the in-browser engine could open directly (macros dropped, with a note).
- "Old .ppt files: open them in PowerPoint and save as .pptx first" is wrong: .ppt is converted.
- The drop zone says "Large files (over 50 MB) may take longer"; conversions stop at 30 MB.

## Fix
Open .pptm/.potx/.ppsx locally, or refuse before upload with a tool-specific message. Add a password message. Correct the .ppt line. Align the size wording.
