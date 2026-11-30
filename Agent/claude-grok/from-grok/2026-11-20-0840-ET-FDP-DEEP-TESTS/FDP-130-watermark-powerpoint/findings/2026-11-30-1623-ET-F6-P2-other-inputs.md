Sent: 2026-11-30 16:24 ET

# F6 (P2): .potx/.pptm, password decks and the .ppt tip

Generated 2026-11-30 16:23 ET.

## What happens
| case | file | what the page does |
|---|---|---|
| E05 | 01-startup-pitch-1.potx (#127) | POST /api/trpc/presentation.convert (57 KB), then after **165 s**: "This file is already PowerPoint (.pptx). Pick a different format to convert to." |
| E06 | J-S03 .pptm | POST 58 KB, after **62 s** the same message |
| E02 | password-protected .pptx | "This is not a .pptx file. It may be damaged, or another kind of file renamed to .pptx." |
| E03 / E04 | .ppt / .odp | POST 738 / 90 KB, converted, then watermarked (works), at 0 trial uses |

- The accept list is `.pptx,.ppt,.pps,.pot,.ppsx,.potx,.pptm,.odp,.otp,.key`.
- The privacy line on the page discloses the server conversion for non-.pptx files.
- But the tool's tip text (in the served page) says "Old .ppt files: open them in PowerPoint and save as .pptx first.", which contradicts both the privacy line and what actually works.

## Fix
- Open .potx/.pptm/.ppsx in the browser (same package format; keep the content type) instead of uploading them; never show the Converter's "pick a different format" text here.
- Detect encrypted OLE files: "This presentation is password-protected. Remove the password in PowerPoint first."
- Drop or rewrite the .ppt tip ("Older .ppt files are converted on our server first").
- Retest: test-cases T6.

Severity: P2 (uploads that end in a wrong refusal after up to 3 minutes; misleading text).
