Sent: 2026-11-30 06:51 ET

# F5 (P2): GIF encoding: timing steps, frame count, banding, portrait size

- 5 frames a second (`fps=5`): every slide is one full frame plus 1x1 filler frames of 20 cs. Times round to 0.2 s (1.3 s per slide plays 1.4/1.2/1.4…), and a 90 s GIF has 450 frames (X API limit 350; analysis/targets.md).
- One palette for the whole GIF: gradients band (41 grey levels on a 0–255 ramp, W03 slide 2).
- Local test (analysis/palette/): `-fps_mode vfr` writes one frame per slide with its own delay (6 frames instead of 50, same size, centisecond timing). A palette per slide (`stats_mode=single`, `new=1`) doubles the grey levels but makes the file ~10x bigger: offer it as "Best colours (bigger file)".
- Portrait decks: Large = 800 px wide → A4 is 800x1132 (X max 1080 high). Cap the long side.
- Overrides under 1 s become 1 s with no message (H04 slide 4: 0.5 → 1.0).
