Sent: 2026-11-30 02:58 ET

Sent: 2026-11-30 02:57 ET

# F3 (P2): HEIC photos lose shadows and highlights (full-range flag ignored)

**Intent:** rotating an iPhone photo must not change its tones.

**Test:** H04-grey-ramp.heic, rows 0..255. heif-info: nclx, BT.709 primaries, sRGB transfer, BT.601 matrix, **full range flag 1**. iPhones write full range too. Pillow-heif decodes it exactly (0,16,128,235,255 → same).

**Tool's preview (Chromium, Firefox, WebKit, identical):**
| Source level | 0 | 16 | 32 | 128 | 224 | 235 | 240 | 255 |
|---|---|---|---|---|---|---|---|---|
| Tool output | 0 | **0** | 19 | 130 | 242 | **255** | 255 | 255 |

That's 17 dark rows crushed to black and 21 bright rows blown to white (38 of 256 levels), with contrast stretched in between. On the reference picture, light grey 235 → 255 and red 220 → 234: about 23 dB vs a correct decode.

**Cause:** shared `decode-FhcfcYDY.js` → `heic2any` (old libheif build) treats the file as video range (16–235) and expands it.

**Scope:** every tool that opens HEIC through this chunk (#102 heic-to-jpg, #106, #107, Convert Image).

**Fix:** a decoder that honours nclx `full_range_flag` (current libheif-wasm), or skip the expansion when the flag is set. Retest with H04.
