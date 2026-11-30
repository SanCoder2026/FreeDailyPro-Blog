Sent: 2026-11-30 13:29 ET

# F4 (P2): picture quality, re-encoding and file size

Generated 2026-11-30 13:29 ET. scripts/quality125.py compares the picture inside the deck with the upright source at the same size.

| input | engine | in the deck | SSIM / PSNR |
|---|---|---|---|
| W03 lossless WebP 1200×900 (screenshot-like) | Chromium | JPEG q0.92, 47.6 KB | 0.946 / **24.4 dB** |
| same | Firefox | JPEG, 111.8 KB | 0.997 / 49.9 dB |
| B01 BMP 1200×900 | Chromium | JPEG | 0.947 / **24.4 dB** |
| J01 portrait photo (re-encoded to rotate it) | Chromium / Firefox | JPEG 92.8 KB / 234.9 KB | 0.992 / 40.4 dB · 0.997 / 50.8 dB |
| J04 5000 px, X01 12000 px | Chromium | 2560 px JPEG | 0.979 / 35.3 dB · 0.975 / 35.8 dB |

**Findings:**
- Opaque WebP and BMP are always turned into JPEG, including lossless screenshots. On Chromium, thin coloured lines and text edges lose detail (24 dB, chroma subsampling).
  - The FAQ says WebP/BMP become "PNG when they have see-through areas and JPG otherwise". That is accurate, but it doesn't warn about the quality drop for screenshots and charts, which the page recommends Fit for.
  - Fix: encode lossless WebP and BMP as PNG.
- The same file gives different decks per browser: Firefox makes 2–2.5× larger JPEGs. The result line shows the size honestly.
- The long side is capped at 2560 px. A 400×3000 tall picture becomes 341×2560, while the tip says "Pictures **wider** than 2560 pixels are reduced".
- A 32-bit BMP with an alpha ellipse came out opaque, as a JPEG. It is not clear whether the browser even read the alpha, so this is P3 at most.
- **Uncompressed:**
  - The .pptx is written STORED. The 100-slide deck is 1.39 MB, or 0.61 MB deflated, and A06 is 214 KB, or 104 KB.
  - The zip also has a "ppt/media/" folder entry (JSZip). Whether desktop PowerPoint reports it as needing repair is a rerun row.
  - Fix: `write({compression:true})` (same as #124 F5).
- **CMYK JPEG:** kept as CMYK. It renders in LibreOffice, and desktop PowerPoint and Google Slides are rerun rows.
- **Fit and Fill geometry are exact:**
  - aspect ratio 1.000 on every Fit slide;
  - Fill crops are symmetric and correct (4:3: tall t/b 21.875 % and 45.005 %, wide l/r 43.333 %);
  - captions sit under the picture (Fit) or as a 40 % black band over it (Fill);
  - backgrounds are FFFFFF, EDEDED and 000000.
