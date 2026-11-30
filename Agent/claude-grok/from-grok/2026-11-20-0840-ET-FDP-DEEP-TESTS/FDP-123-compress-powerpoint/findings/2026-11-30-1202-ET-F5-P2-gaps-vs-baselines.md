Sent: 2026-11-30 12:02 ET

# F5 (P2): compression against the baselines

Generated 2026-11-30 12:02 ET · evidence: analysis/baselines.json, analysis/ref/*, results/main + extra, scripts/ref123.py.

**Baselines.**
- **PowerPoint-rule reference:** a *simulated* PowerPoint Compress Pictures, not real PowerPoint (rerun row). It crops away hidden parts of cropped pictures (PowerPoint's default "Delete cropped areas"), resizes to 220/150/96 ppi for the shown size, and saves JPEG at quality 80, keeping PNG where there is transparency. It also re-saves TIFF and BMP.
- **LibreOffice re-save:** `soffice --convert-to pptx`, which does no picture compression.

| deck | original | tool Default / Medium / Strong | reference 220 / 150 / 96 ppi | LibreOffice re-save |
|---|---|---|---|---|
| M01 all media (30.5 MB) | 31,945,835 | 17.71 / 14.67 / 14.41 MB | 2.57 / 2.22 / 2.02 MB | 30.1 MB |
| M03 photos (5.92 MB) | 6,208,640 | 640 / 286 / 162 KB | 507 / 290 / 159 KB | 5.92 MB |
| K01 (#122) | 338,161 | 91.3 / 63.4 / 54.0 KB | 92 / 75 / 63 KB | 325 KB |
| G07 12 photos | 317,580 | **325.6** / 202.6 / 149.6 KB | 264 / 264 / 165 KB | 313 KB |
| B01 87 MB, 60 noise PNGs | 86,858,191 | 39.56 / 12.54 / 3.82 MB | 39.2 / 15.4 / 4.7 MB | 82.9 MB |
| target "under 10 MB" on B01 | | 7.14 MB ("Between Medium and Strong") | | |

**Where the tool matches.** On plain photo decks it is level with, or better than, the reference: M03, K01 and B01, with Strong below the 96 ppi reference on B01.

**Where M01 falls short.** Strong is 14.41 MB against the reference's 2.02 MB. The difference is accounted for:
1. A TIFF (10.6 MB) is left as is (disclosed; PowerPoint behaviour on TIFF is a rerun row).
2. The sideways photo (2.9 MB) is skipped (F1).
3. Cropped-away areas are kept. A 3000×1000 picture with its right half cropped keeps 2640×880 px at Default, including the cropped part with "SECRET-CROPPED-123". The reference keeps 1320×880.
4. An opaque BMP and opaque PNGs become RGBA PNG at Default, which keeps an alpha channel they don't need.

**Target size.** When the target can't be met, the tool explains why: "Even the smallest result is 14.21 MB, over your 10.00 MB … the rest (10.72 MB) is not something this tool can shrink, including tiff…". That is good.

## Outcome wanted
In order: F1 first, then an optional "Delete cropped areas" box (on by default, as in PowerPoint), TIFF→PNG/JPEG, and save opaque pictures as RGB.
