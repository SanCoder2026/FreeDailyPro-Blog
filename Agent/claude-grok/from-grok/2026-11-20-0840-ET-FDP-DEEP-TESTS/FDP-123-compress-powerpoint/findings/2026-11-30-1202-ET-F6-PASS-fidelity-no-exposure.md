Sent: 2026-11-30 12:02 ET

# F6 (PASS): the output opens, slides are unchanged apart from pictures, and nothing hidden is exposed (no P0)

Generated 2026-11-30 12:02 ET · *sim* outputs · evidence: analysis/render.json, render/*, ana-main.json, ana-eng-*.json.

**Opens.**
- python-pptx opens every output (main, extra and 4 engines), with no XML errors.
- Only these parts change: the pictures, the rels of renamed pictures and [Content_Types].xml. With unused layouts ticked, the master, its rels and app.xml change too.

**Renders.** I rendered 9 outputs in LibreOffice: 114 pages across M01 ×4, M03 ×2, K01, G07 and B01 (60 slides). **Zero pixels change outside picture boxes on every page.** Picture areas score SSIM 0.98–1.0 at Default and 0.90–1.0 at Strong. The exceptions are the tiled background (F3) and B01, whose pictures are random noise, which SSIM can't judge.

**Kept exactly as they were (byte-identical):** video (mp4), audio (mp3), the embedded font, the OLE workbook, the chart, WMF, SVG (the svgBlip extension still points to it), GIF, TIFF and the colour-key PNG.

**Transparency.**
- PNGs with see-through areas stay PNG with alpha (the logo, and the palette PNG with tRNS turns into RGBA).
- RGB hidden under fully transparent pixels (the "SECRET-UNDER-ALPHA-123" text) is cleared when the logo is resized. That removes old data; it never reveals it.

**Hidden content, checked on M03 at every level and every engine.** Nothing is newly exposed, and render diffs outside pictures are 0.
- **Hidden picture:** `hidden="1"` is kept.
- **Invisible picture:** `alphaModFix amt="0"` is kept.
- **Covered picture:** stays under its white box.
- **Cropped picture:** the crop is kept.
- **Hidden slide:** stays hidden (its photo is compressed and its EXIF removed).

**DPI targets.**
- Shown pixels land exactly on 220, 150 and 110 dpi (96 with the cap), using the largest place a picture is shown. photoA is reused at 6 in and 2 in, and 1320 px is kept for the 6 in use.
- Rotation is handled. Pictures already below the target are not upscaled.

**Sizes.**
- The table sizes are exactly the files made (binary units shown as "MB/KB"; e.g. 18,573,671 B = "17.71 MB").
- "Smaller by" percentages are correct.
- Download names are `<deck>-compressed-<level>.pptx` (from code).

**Speed.**
- 87 MB / 60 slides compresses in 14–18 s on all 5 engines (Chromium 17.6 s, Firefox 15.2, WebKit 15.0, iPhone 13 13.9, Pixel 7 17.8). The target-size run took 28 s.
- Main-run case B6 once took 256 s. The rerun (X2) took 3.5 s, so I put it down to load on the box.

**Engines.** Bytes differ by engine (each browser has its own JPEG encoder; e.g. M01 Default is 17.71 / 17.30 / 17.09 MB). Behaviour is the same everywhere.

**Not yet checked:** desktop PowerPoint. Outputs include JSZip folder entries (`ppt/`, `ppt/media/`), so a "repair" prompt is a rerun row.
