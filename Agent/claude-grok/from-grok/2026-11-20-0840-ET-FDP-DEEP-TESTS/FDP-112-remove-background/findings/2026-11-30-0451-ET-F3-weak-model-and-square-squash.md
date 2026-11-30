Sent: 2026-11-30 04:51 ET

# F3 (P2, verified live, all engines): weakest open model, picture squashed to 320 × 320
- Model: `/models/u2netp.onnx`, 4.57 MB, sha256 309c8469258d…, **identical to rembg's u2netp** (U²-Net small, 2020). WASM only (`executionProviders:["wasm"]`), no WebGPU.
- Pipeline (backgroundRemoval-BsrH7W4M.js): `drawImage(img,0,0,320,320)` (aspect not kept) → model → min–max stretch → 320 × 320 alpha → scaled up to the output.
- Ground truth (56 images): mean IoU **0.645** (rembg u2netp 0.638, u2net 0.630, **IS-Net 0.805**).
  - Cars 0.64 vs IS-Net 0.97; products in scenes 0.67 vs 0.94 (watch 0.54, camcorder 0.20, microphone 0.00); thin structures 0.46 vs 0.96 (eyeglasses 0.14, bicycle 0.37); glass 0.36 vs 0.49; busy/plants 0.51 vs 0.77.
  - Fine: portraits 0.92, animals 0.90, shoe on studio white 0.98, car on plain grey 0.95.
  - **Logo on white loses its wordmark** (Y1), an already-transparent logo loses its black text (Y10), text on a photo 0.14 (Y4).
  - No subject (Y9 gradient) → 6 % of pixels kept as translucent "subject", no warning (min–max stretch).
- Evidence: analysis/summary112.md, analysis/img/S2-products-cars, S4-logo-text, S5-thin-busy-nosubject.
- Fix: IS-Net int8 (Apache-2.0, ~45 MB) on WASM, optional BiRefNet-lite (MIT) on WebGPU; letterbox instead of squash; empty-result check. Avoid RMBG-1.4/2.0 (non-commercial) and AGPL packages. Owner Q3.
