Sent: 2026-11-30 22:07 ET

# F4 · P3 · .pptm/.potx refused; circular .ppt message; password decks now recognised

Generated 2026-11-30 22:07 ET. Evidence: evidence/results/side/side.json, evidence/results/side/drop-*.png, B-chromium lk-F0x / ul-ppt dom.

- **.pptm / .potx** (real and renamed): toast "'F06-real.pptm' can't be used here" + Presentation Converter link; nothing uploaded (no POST over 20 KB). The accept list is `.pptx,.ppt`. Office's agile lock works on .pptm/.potx too; other PowerPoint tools on the site accept them.
- **.ppt in Lock mode:** "This file needs converting to .pptx first. **Drop it on the file box of a PowerPoint tool**, or use Presentation Converter." The user is already on a PowerPoint tool's file box. The .ppt is not uploaded (validation is by name).
- **.ppt in Unlock mode:** "This is not a password-protected .pptx. Old .ppt files are not supported: open it in PowerPoint and save it as .pptx first." A different message for the same file.
- **Password decks (cross-tool known issue):** **fixed here.** F04 (Office agile) and P2 in Lock mode: "This file already has a password. Switch to Unlock if you want to take it off." Unlock with a wrong password: "That password is not correct."
- Not a deck (F08): "This is not a .pptx file. It may be damaged, or another kind of file renamed to .pptx." ✓
- Drop zone: "Large files (over 50 MB) may take longer or run out of browser memory"; 48 MB locked in 1.9 s (Chromium).

## Fix
Accept .pptm/.potx (keep the extension in the output) or say why not on this page; replace "Drop it on the file box of a PowerPoint tool" with "Open it in Presentation Converter to make a .pptx, then come back"; use one .ppt message in both modes (Q5).
