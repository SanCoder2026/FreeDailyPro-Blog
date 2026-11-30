Sent: 2026-11-30 06:51 ET

# F3 (P1): wrong colours on slides after the first

- Deck G08-colours.pptx: slide 1 four styled shapes, slide 2 twelve flat swatches (no theme style).
- In the GIF (640 px, 2 s), slide 2: C00000 ok; **FF0000 → (200,0,0)**; FFC000 ok; **FFFF00 → (254,195,0)**; **92D050 → (175,169,98)**; 00B050 ok; **00B0F0 → (0,114,197)**; 0070C0 ok; **002060 → (39,39,39)**; **7030A0 → (122,80,96)**. Max error 75 RGB. Same in Chromium, Firefox, WebKit, iPhone 13, Pixel 7 (analysis/colour-errors.txt).
- Also seen on G02 slide 5 (shapes): FFC000 orange drawn yellow.
- The slide drawing is right (the drop preview JPEG of slide 1 has the right colours, and slide 1 in the GIF is right); the palette step is wrong.
- Cause: `nt()` builds one palette for the whole GIF with `palettegen=stats_mode=diff` (counts only pixels that change), so the colours of later, static slides are under-represented.
- Local reproduction with ffmpeg 7.1 and the same filters (analysis/palette/): `fdp-same.gif` max error 112; `fix-full.gif` (`stats_mode=full`) max error 4 at 44.7 KB vs 40.5 KB; `fix-single.gif` (palette per frame) max error 5 but 246 KB.
- Picture: analysis/K01-colour-bug.png.
