Sent: 2026-11-30 20:58 ET

# F5 · P2 · Other inputs: .pptm/.potx uploaded then silently dropped; .ppt line wrong; password deck misreported

Generated 2026-11-30 20:57 ET. Run LF-chromium (20:40 ET): D1 + one format file each; requests recorded.

| file | POST to /api/trpc/presentation.convert | page result |
|---|---|---|
| F01 .pptm (really a .pptx, 99,311 B) | **132,496 B** (whole file, base64) | not added, **no message**; "Add at least one more presentation to merge." |
| F02 .potx (renamed .pptx) | **132,496 B** | same, no message |
| F06 real .pptm (macros) | **58,659 B** | same, no message |
| F07 real .potx | **1,246,435 B** | same, no message |
| F05 .ppt (529,408 B) | **705,952 B** | **converted and added** ("F05-legacy.pptx · 6 slides"); size mismatch → pictures; merged |
| F04 password .pptx | none | "This is not a .pptx file. It may be damaged, or another kind of file renamed to .pptx." (wrong reason) |
| F08 text renamed .pptx | none | same message (right) |

- The page discloses that "Any other presentation file (.ppt, .pps, .pot, .odp, .otp, .key and similar) is sent to our server first, converted to .pptx and deleted right after", so the upload itself is disclosed. But:
  - .pptm and .potx are sent and then **dropped without any message**. The user paid the privacy cost for nothing and doesn't know why the deck isn't there. These are zip packages the browser engine can read directly (rename the content type).
  - The tip "Old .ppt files: open them in PowerPoint and save as .pptx first" is wrong: .ppt is converted on the server.
  - A password-protected deck is called "not a .pptx file". It should say "This deck is password-protected; remove the password in PowerPoint first".
- The main drop input accepts `.pptx,.ppt,.pps,.pot,.ppsx,.potx,.pptm,.odp,.otp,.key`, but "Add more" accepts only `.pptx`, so a second .ppt cannot be added from the picker.

## Fix
Read .pptm/.potx/.ppsx/.potm locally (macros dropped, with a note), or refuse them before upload with a message. Correct the .ppt line. Add a password message. Use one accept list for both inputs.
