Sent: 2026-11-30 04:22 ET

# F5 (P2, verified live): thin lines and small text erode; no line-art mode
- V02 line art (1–4 px strokes) at Colors 2 or 8 (byte-identical): 1-px lines nearly vanish; 23.1 dB, 18 KB. potrace: 31.2 dB, 5.6 KB.
- V03 text 12–72 px: small text thin and broken; 20.8 dB, 51 KB. potrace: 25.6 dB, 24 KB.
- The page itself says there is no B/W or line-art mode, and there are no detail/smoothing controls (verified live).
- Evidence: analysis/img/S5-lineart-text-zoom.png, S7, S8; baseline/V02*, V03*.
- Fix: B/W/line-art mode with a threshold and Bezier fitting; detail/smoothness presets. Owner Q4.
