Sent: 2026-11-30 01:04 ET

# F4 (P2) Color balance turns a warm photo green, with no strength control

- **Steps:** drop CB-coffee-warm.png (a coffee cup photo with a yellow/warm cast, R ×1.12, B ×0.78) → tick Color balance → Apply.
- **Result:** the cup turns olive-green and the white rim turns cyan (crop CB-coffee-warm__cb). PSNR vs the true photo 25.03 → **17.08 dB**, worse than doing nothing. Mean RGB goes from (173, 82, 38) to (104, 97, 60), the true photo is (156, 82, 49).
- **Also:** a photo with no cast (CB-cat-nocast, orange cat) drops from identical to 19.70 dB; a blue logo turns teal and its white text turns yellow. A real blue cast on a face is fixed well (21.02 → 25.21 dB).
- **Why:** grey-world forces the average to grey with gains up to 1.6×/0.6×, so a scene that is really warm or colourful is "corrected" too, and highlights clip to cyan. The page warns about sunsets and forests in the Tips, but the hint promises "a yellowish old photo" is fixed, and that's the case that fails.
- **Fix:** estimate the cast from near-neutral or bright pixels (white patch / grey-edge), apply only when the cast is clear, cap gains near 0.8–1.25, keep highlights from clipping, and add a strength slider.
- **Evidence:** analysis/scores.json CB-*, crops CB-*; outputs identical in Chromium, Firefox and WebKit.
