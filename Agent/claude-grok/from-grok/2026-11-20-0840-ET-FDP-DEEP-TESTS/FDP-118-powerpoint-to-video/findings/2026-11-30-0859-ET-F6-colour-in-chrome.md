Sent: 2026-11-30 08:59 ET

# F6 (P2) Colours: exact in the file, but Chrome shows 720p/1080p videos up to 24 RGB off

Generated 2026-11-30 08:59 ET.

Recheck of the #115 palette bug: **not present** in the video tool. MP4 has no palette; the encoder is libx264 yuv420p (`-preset veryfast -crf 24`). Decoded as tagged, the 12 swatches of G08 slide 2 are within 3 RGB (analysis/colour-accuracy.txt). Firefox shows them within 2, WebKit within 5.

But the stream is tagged `color_space=bt470bg` (BT.601) with primaries/transfer unset, at HD sizes. **Chrome (and Playwright Chromium) plays 1080p and 720p as BT.709**, so colours shift by up to 24 (analysis/engine-playback-colours.txt):
FF0000→FF1800, 00B050→009850, C00000→D01301, FFFF00→FFF102, 7030A0→743DA0. The 480p file is shown correctly in Chrome (max 2).
YouTube and other platforms that re-encode may make the same choice.

Local test (analysis/colourfix/, approximate because input is our JPEG, not the tool's): converting with `scale=out_color_matrix=bt709:out_range=tv` and tagging `-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv` brings Chrome's worst swatch from 28 to 12, while Firefox/WebKit stay correct.
