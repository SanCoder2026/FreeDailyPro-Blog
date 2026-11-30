Sent: 2026-11-30 15:19 ET

# F3 (P2): SmartArt breaks outside PowerPoint; .potx, .ppsx and .pptm are uploaded and then refused

Generated 2026-11-30 15:18 ET.

**SmartArt (D01)**
- The diagram frame is scaled (1.57 × 1.03 in → 10 × 6.53 in), but `ppt/diagrams/drawing1.xml` (the cached drawing) is left byte-identical at the old size.
- LibreOffice, and other apps that draw from the cache (Google Slides, Keynote), show the diagram at its old size in the top-left corner. In the render it is a tiny dot: the SmartArt effectively disappears (exposure-before-after.jpg, row 2 right).
- The tool does say "1 SmartArt diagram were resized as frames only; the layout inside is not recalculated." But it doesn't say that it will look wrong outside PowerPoint.
- Whether desktop PowerPoint redraws it is a rerun row.
- **Fix:** scale the dsp drawing's xfrm by the same factors, or remove the drawing cache so PowerPoint rebuilds it. In the note, say "may look wrong in LibreOffice or Google Slides".

**Formats**
- The file picker accepts .pptx, .ppt, .pps, .pot, .ppsx, .potx, .pptm, .odp, .otp and .key.
- **.potx, .ppsx and .pptm (X02, X03, E06):**
  - The file is **uploaded to the server** (1.2 MB POST for a 0.9 MB file), then refused after about 31–62 s: "This file is already PowerPoint (.pptx). Pick a different format to convert to."
  - These are OOXML files the resizer could handle locally.
  - The message is wrong for this tool, which has no format to pick.
  - The upload is technically covered by "any other presentation file is sent to our server", but it isn't needed.
- **.ppt and .odp (E04, E05):** converted on the server, then resized in the page, which works. The page says this.
  - But the How-to says "Old .ppt files: open them in PowerPoint and save as .pptx first." That contradicts the page (F5).
  - The conversion runs at 0 trial uses (Q3).
- **Password-protected .pptx (E03), an empty file and a truncated file:** all get "This is not a .pptx file. It may be damaged, or another kind of file renamed to .pptx." For an encrypted deck, the message should say it is password-protected (same as #123).
- **Fix:**
  - Treat .potx, .ppsx and .pptm as OOXML in the browser. Keep the main part's content type, or switch it to presentation and say so.
  - Show a resize-specific error.
  - Detect encryption (an OLE file holding EncryptionInfo).
