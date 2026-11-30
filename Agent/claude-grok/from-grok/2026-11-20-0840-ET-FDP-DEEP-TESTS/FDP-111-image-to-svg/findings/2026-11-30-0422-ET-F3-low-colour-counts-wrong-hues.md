Sent: 2026-11-30 04:22 ET

# F3 (P2, verified live, all engines): low colour counts give wrong colours; tips recommend them
- imagetracer GENERATE palette: below 8 colours it seeds a **grayscale** palette; clustering (3 cycles) can't pull it to the real hues.
  - V01 (red circle, blue square, green triangle, black ACME) at 2: all purple-grey, 15.8 dB. At **4: red and blue → purple, black text → green**, 17.1 dB, 259 paths, 44 KB (2× the size of 8). At 8: correct, 28.9 dB, 22 KB.
  - V12 (same logo on transparency) at 8: greens and text dark green, 23.1 dB.
  - V18 red+blue at 4: 116 paths (113 slivers) vs 3 at 3 colours.
- The page tip "Start low, at 4 to 8" and the blog "try 4 first" lead users into this.
- At 8+: RGB cube + `Math.random()` fill → non-deterministic for 12/16/30/32 (M04: 362,292 vs 361,393 B at 12; 733,299 vs 673,323 B at 30); engines differ for the same reason.
- Evidence: analysis/img/S1-logo-colours.png, S2-redblue.png; live/svg/Q01-*.svg, M04-*.svg.
- Fix: palette from the image's own pixels (k-means/median cut, fixed seed) for every count; until then advise "start at 8".
