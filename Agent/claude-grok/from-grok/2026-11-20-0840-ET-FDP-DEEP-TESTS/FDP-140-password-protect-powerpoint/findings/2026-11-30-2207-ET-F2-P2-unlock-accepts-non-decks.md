Sent: 2026-11-30 22:07 ET

# F2 · P2 · Unlock "succeeds" on a locked Word file and offers a .pptx download (charged)

Generated 2026-11-30 22:07 ET. Evidence: evidence/results/B-chromium/blobs/ul-word.dom.txt, case-ul-word.png, ul-word.sim.pptx (excluded if large; listed in MANIFEST), ana140.json.

## Seen
- Input: a Word document locked with the same Office agile encryption ("Word-Lock-1"), named P5-locked-word-renamed.pptx.
- Unlock mode → "The password has been taken off a copy of the file. Your locked original is unchanged." → preview "Drawing slide…", "Slide 1 of 0" → **"Download the unlocked file · Download uses 1 trial use"**.
- The built file (5,038 B) contains **word/document.xml and no ppt/presentation.xml**; it would download as `P5-locked-word-renamed-unlocked.pptx` and not open in PowerPoint.
- Lock mode does validate the deck (SlideUi check), Unlock mode does not validate what comes out.

## Fix
After decrypting, check the package for ppt/presentation.xml; if it is a Word/Excel package say "This is a locked Word (or Excel) file, not a presentation" and do not offer Download or count a use. Optional: point to the matching tool if one exists (Q4).
