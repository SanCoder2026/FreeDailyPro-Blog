Sent: 2026-12-06 08:02 ET

# Test cases — #239

N/A: typo set on numeric fields (all four controls are selects). Site search was not used as a typo surface.

Ran
- Load, strip, usage.check (Professional, 10, remain 0, $1, $4.99).
- Reject .txt and .png; accept fake.gif and png-as.gif by name.
- Compress hang on fake.gif (90 s, no error, no toast).
- Upload privacy (no GIF POST; ffmpeg GET from jsDelivr).
- Sticky settings after Reset + re-upload.
- Compress at remain 0: preview, toast, no lock; Firefox repeat.
- Download at 0: cap dialog, no file, no usage.log, toast still visible.
- Ctrl+P / page.pdf print guard ($1).
- Day Pass email prompt (stopped).
- Isolated outputs: default last frame, variable delays, transparency, plays-once loop, width 240, 40-frame resize, colours 16 vs 256, fps 5, target 1 MB on medium and on a 1.08 MB GIF, default / colours16 / width320 on the large GIF.
- axe desktop + 390; overflow 320/360/390; /es; locales HEAD; blog guesses; JSON-LD; banned-word flag scan; 5 hunts; #238 remain check.

Not run
- Official DownloadButton and same-file re-download (no remain).
- WebKit / iPhone.
- Drive / cloud save (guest).
- A GIF actually over 100 MB (verdict is unit-tested in identical gifOps on #238).
- Payment submit / cards.
