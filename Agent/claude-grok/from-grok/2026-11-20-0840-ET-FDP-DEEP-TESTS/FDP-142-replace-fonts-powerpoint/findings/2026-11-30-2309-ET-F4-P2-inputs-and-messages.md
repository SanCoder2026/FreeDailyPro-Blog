Sent: 2026-11-30 23:10 ET

# F4 (P2, cross-tool): inputs, uploads and messages

Generated 2026-11-30 23:09 ET. Evidence: evidence/results/A/log.json (`fdpPosts`), blobs/F0*.dom.txt, screenshots case-F0*.

| input | network | page says | note |
|---|---|---|---|
| F01 .pptx renamed .pptm, F02 renamed .potx | POST `presentation.convert` 132,496 B | "F01-types-renamed.pptm: This file is already PowerPoint (.pptx). Pick a different format to convert to." | uploaded, then refused with a converter message that makes no sense here |
| F06 real .pptm | POST 58,659 B | same | same |
| F07 real .potx | POST 1,246,435 B | same | same |
| F05 .ppt | POST 705,952 B; converted; 5 fonts listed | (works) | disclosed ("Any other presentation file (.ppt, .pps, .pot, .odp, .otp, .key and similar) is sent to our server first…"); but the tip says "Old .ppt files: open them in PowerPoint and save as .pptx first" and the drop box says "See every font in it and swap them, in your browser" |
| F04 password-protected .pptx | none | "This is not a .pptx file. It may be damaged, or another kind of file renamed to .pptx." | wrong reason (cross-tool) |
| F08 text file named .pptx | none | same | ✓ |

The upload notice lists .pot but not .potx or .pptm; those are uploaded and then refused. Not a P0: the notice says other presentation files are sent, and the server says it deletes them right after.

Fix: check the real type before uploading; accept .pptm/.potx in the browser (they are the same package) or refuse them before upload with a clear sentence; update the .ppt tip; detect an encrypted package and say "password-protected".
