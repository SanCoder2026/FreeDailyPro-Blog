Sent: 2026-11-30 04:51 ET

# F4 (P2, verified live): soft, blurred edges and translucent holes
- The 320-px mask is stretched to up to 2000 px, so the edge is a wide blur. Share of semi-transparent pixels vs ground truth: portrait R1 4.9 % vs 0.8 %; shoe on white 9.4 % vs 1.0 %; car on grey 11.9 % vs 1.2 %; monkey F1 21.5 % vs 5.2 % (with 24 % of the subject not fully opaque).
- See-through patches inside subjects (R1 ear/head, F1 arm), and background "ghosts" kept at low alpha beside subjects (F1, C-dis-Car1).
- Semi-transparent object (Y8, 50 % glass disc on a photo): IoU 0.42, MAE 0.37; real partial alpha not recovered.
- Colours where alpha = 255 are untouched (PSNR ∞); 256 alpha levels; PNG RGBA.
- No feather/shrink/refine or erase/restore control (verified live: only Download PNG and Reset after a result).
- Evidence: analysis/img/Z1-hair-edge-zoom.png, S1-portrait-fur.png, S3-glass-semi.png.
