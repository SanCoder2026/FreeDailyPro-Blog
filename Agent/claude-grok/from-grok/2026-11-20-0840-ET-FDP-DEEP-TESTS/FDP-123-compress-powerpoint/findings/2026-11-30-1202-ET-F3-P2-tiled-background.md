Sent: 2026-11-30 12:02 ET

# F3 (P2): a picture-tiled slide background changes its pattern

Generated 2026-11-30 12:02 ET · evidence: analysis/render.json (A1 strong, A2 dpi96: slide 8 SSIM 0.26/0.23), analysis/render/SRC-M01/p-8 vs OUT-A1-M01-levels-strong/p-8, code pictureCodecBrowser lines 211–275.

- **What happens:** M01 slide 8 has a background picture fill tiled at 25 % (`<p:bg><a:blipFill><a:tile sx="25000"…>`).
  - The tool protects tiled fills inside shapes (`noResize` when `<a:tile>` is present). Background fills are outside the shape tree, so they fall back to "full slide, not tiled" and get resized at Strong (1600 → 1467 px).
  - Tile size follows the picture's pixel size, so in LibreOffice the pattern repeats 3.5 times instead of 3.2 across the slide, and everything in the background shifts.
- **Claim contradicted:** the page says "It never changes the slide itself: the same text, layout … and picture frames".
- **Also check in PowerPoint (rerun row):** re-saved JPEGs lose the source's DPI header, and PowerPoint uses DPI for tile size. Tiles could change size even at Default, where the pixel size is unchanged.

## Outcome wanted
Treat any `<a:tile>` blipFill (background, layout or master) as no-resize, and keep the source JFIF/pHYs DPI when re-saving.
