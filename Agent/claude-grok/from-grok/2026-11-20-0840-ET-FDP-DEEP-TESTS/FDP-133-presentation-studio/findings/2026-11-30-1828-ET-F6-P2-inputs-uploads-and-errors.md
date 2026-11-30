Sent: 2026-11-30 18:28 ET

# F6 (P2, live): formats, uploads and error messages

Generated 2026-11-30 18:28 ET. POST sizes from the request log (live/inputs*/result.json).

| input | what happens | upload |
|---|---|---|
| .pptx | runs in the tab | none (max POST 443 B telemetry) |
| .ppt / .odp / .key (S04, S05, F03, P01b, P01c) | converted on the server, then processed; output opens in LibreOffice and python-pptx | **705,952 / 49,556 / 295,733 / 738,038 / 90,182 B** to /api/trpc/presentation.convert – as the page says |
| **.pptm / .potx / .ppsx** (J-S03, R07) | **uploaded** (58,661 / 1,246,436 / 1,246,432 B), then refused: "This file is already PowerPoint (.pptx). **Pick a different format to convert to.**" – there is no format picker on this page | yes, for nothing |
| password-protected .pptx (C04) | "This is not a .pptx file. It may be damaged, or another kind of file renamed to .pptx." | none |
| empty / truncated .pptx | same message (fine) | none |
| **.docx** (D01-everything) | **nothing at all**: no message, the drop box stays empty | none |

- Uploads happen as soon as the file is chosen (before any step is ticked or "Prepare the deck" is pressed). The page text says so, but the .pptm/.potx/.ppsx uploads are pointless: the browser can open them (they are the same format with another content type) – #128 F3 / #130 F6 / #119 F4.
- **Word hidden text (#131 F1): not applicable.** The Finisher has no Word import (verified: .docx dropped → nothing happens). Point Word users to Word to PowerPoint, which carries the #131 fix list.
- Server conversion keeps the same private data the .pptx path keeps (F2) and the photo GPS.

## Fix
Accept .pptm/.potx/.ppsx in the browser (rewrite the content type, warn that macros are dropped); never upload them. Password decks: "This deck is password-protected. Remove the password in PowerPoint (File › Info › Protect) and try again." .docx: "This is a Word file. Use Word to PowerPoint first." Ask before uploading ("This .ppt will be sent to our server to convert. Continue?").
