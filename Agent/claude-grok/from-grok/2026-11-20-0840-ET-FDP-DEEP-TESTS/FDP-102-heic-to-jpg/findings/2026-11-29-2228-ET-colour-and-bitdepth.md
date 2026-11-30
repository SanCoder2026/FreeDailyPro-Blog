Sent: 2026-11-29 22:28 ET

Sent: 2026-11-29 22:28 ET

# Colour and bit depth (P2 #1, #2)

| File | Output | PSNR vs colour-managed | PSNR vs raw values | Note |
|---|---|---|---|---|
| S01 sRGB | 2000×1500, sRGB tag | 32.5 | 32.5 | baseline |
| S02 Display P3 ICC | identical size to S01, sRGB tag | 27.0 (Chromium/WebKit), 27.3 (Firefox) | 32.5 / 33.0 | P3 numbers relabelled as sRGB |
| R01 iPhone 11 Pro | 3024×4032 | 26.7 | 27.5 | leans to raw |
| R02 iPhone 8 | 4032×3024 | 28.3 | 28.5 | leans to raw |
| S06 10-bit SDR | 2000×1200 | 9.1 (7.6 Firefox) | 9.1 | noise, no warning |
| S07 10-bit HDR PQ | 2000×1200 | 9.1 | 9.1 | noise, no warning |
| R08 10-bit Sony | none | — | — | no result, no message in 32 s |

Reference: pillow_heif 1.8.1 / libheif 1.23.6 decode, ICC-transformed to sRGB (managed) or taken as-is (raw). Visuals: evidence/analysis/S06-ref-top-fdp-bottom.jpg, S07-….
