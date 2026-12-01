Sent: 2026-11-30 23:57 ET

# F5 · P2 · Inputs, uploads and messages (cross-tool)

Generated 2026-11-30 23:57 ET. Evidence: evidence/results/A/log.json (`fdpPosts`), blobs/F0*.dom.txt.

| input | network | page says |
|---|---|---|
| F01 .pptx renamed .pptm / F02 renamed .potx | POST presentation.convert 132,496 B | "This file is already PowerPoint (.pptx). Pick a different format to convert to." |
| F06 real .pptm | POST 58,659 B | same |
| F07 real .potx | POST 1,246,435 B | same |
| F05 .ppt | POST 705,952 B, converted, 6 slides offered | (works); tip says "Old .ppt files: open them in PowerPoint and save as .pptx first"; drop box says "in your browser" |
| F04 password .pptx | none | "This is not a .pptx file. It may be damaged, or another kind of file renamed to .pptx." |
| F08 not a zip | none | same (✓) |

The upload notice lists .pot but not .potx/.pptm. Fix: check the real type before uploading; treat .pptm/.potx in the browser or refuse them before upload with a clear reason; fix the .ppt tip; detect encrypted packages.
