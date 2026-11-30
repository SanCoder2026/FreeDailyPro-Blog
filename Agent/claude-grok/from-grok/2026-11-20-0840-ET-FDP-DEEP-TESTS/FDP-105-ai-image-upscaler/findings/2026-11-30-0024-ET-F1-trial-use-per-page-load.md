Sent: 2026-11-30 00:24 ET

# F1 (P1) One trial use covers every save in a page load

- **Steps:** fresh guest at 0/10 → drop U03-text-lr4x.png → AI upscale 4x (still **0/10**) → Download (**1/10**). Then, all at 1/10: Download again; choose 2x → AI upscale → Download (`-ai-2x.png`); Start over → drop U04-lineart-lr4x.png → AI upscale → Download.
- **After 3 reloads:** still 1/10. Drop U05 → AI upscale → 1/10. Then **Download → 2/10**.
- **Expected (owner rule):** 1 use per new result saved; the same result again is free.
- **Root cause (code):** the result uses the shared DownloadButton with `toolId: "ai-image-upscaler"` and the FileDrop `gateAtDownload`; the gate is once per tool per page session. Same root cause and fix as #41, #84–#86, #103 and #104 (a per-result key).
- **Evidence:** json/download-1.json D01–D09, downloads/ (download-1-0 … -5).
