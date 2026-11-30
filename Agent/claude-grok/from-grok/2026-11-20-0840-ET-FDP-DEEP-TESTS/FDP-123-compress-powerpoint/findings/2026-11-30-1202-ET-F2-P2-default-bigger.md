Sent: 2026-11-30 12:02 ET

# F2 (P2): Default can make a bigger file, and the size maths compares unzipped bytes

Generated 2026-11-30 12:02 ET · evidence: results/main B3-G07-12photos, extra X3-G07-size200KB, L1-B01-87MB inventory; zip entries listed below.

- **G07 (12 slides, one 1600×1200 JPEG used 6 times, 120 dpi):**
  - Default re-saves the JPEG at the same pixel size (quality 82). The raw bytes drop from 344,535 to 292,199, which beats the 95 % rule, so the new JPEG is used.
  - The original was stored deflated in the zip (276,533 bytes), but the tool writes re-saved pictures with `compression: "STORE"` (292,199 bytes).
  - Result: **Default = 325.6 KB vs the original 310.1 KB.** The table says "not smaller" yet offers a Download, which would cost a trial use.
  - The FAQ says "If a level makes a file that is not smaller, the tool says so and keeps the original pictures". The first half is true; the second is not.
- **Wasted re-save:** pictures already under the dpi limit are still re-saved at the same size (G07 SSIM 0.98; the M01 video poster at 1280×720). Quality drops for about a 5 % gain.
- **87 MB deck inventory:** it says "60 JPEG/PNG pictures found, **82.92 MB of the 82.83 MB** in the file". The pictures appear larger than the file because raw picture bytes are compared with zipped file bytes.

## Outcome wanted
- Compare and report stored (zipped) sizes, and deflate re-saved pictures when that is smaller.
- Skip a picture that isn't being resized unless the saving is real.
- When a level is not smaller than the original, hide its Download or label it "same as your file".
