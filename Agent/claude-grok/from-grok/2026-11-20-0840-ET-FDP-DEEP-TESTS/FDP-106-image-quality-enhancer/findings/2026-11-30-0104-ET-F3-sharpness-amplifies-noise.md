Sent: 2026-11-30 01:04 ET

# F3 (P2) Sharpness doubles grain at its default, while the hint says it leaves grain alone

- **Steps:** drop N-coffee-noise6.png (clean coffee photo + Gaussian noise σ 6, like a phone photo in dim light) → tick Sharpness (defaults: Amount 50%, Noise protection 8) → Apply → compare.
- **Result:** PSNR 32.75 → **25.50 dB**, SSIM 0.815 → 0.665; residual noise 5.9 → 13.5 levels. σ 15: 25.05 → 19.62 dB. JPEG q25: 28.50 → 25.65 dB (blocking emphasised). Visible as speckle in the crop sheet.
- **Why:** the "edge-aware" part is one threshold. Any difference from a 3×3 blur above 8 levels counts as an edge and is boosted ×1; σ 6 noise mostly exceeds 8.
- **What the page says:** Sharpness hint "Sharpens real edges and leaves grain and compression noise alone." Not true at the default. The FAQ explains Noise protection correctly, but users won't reach it before the damage.
- **What works:** Amount 0% + Noise protection 30 is a mild denoise (σ 6: 33.99 dB; σ 15: 27.41 dB), but nothing on the page says so.
- **Fix:** raise the default Noise protection (≈20–25) or set it from a quick noise estimate; reword the hint; optionally add a "Reduce noise" tick (Amount 0, protection 30, or a real denoiser).
- **Evidence:** analysis/scores.json N-*, crops N-coffee-*; cases/C-N-*.
