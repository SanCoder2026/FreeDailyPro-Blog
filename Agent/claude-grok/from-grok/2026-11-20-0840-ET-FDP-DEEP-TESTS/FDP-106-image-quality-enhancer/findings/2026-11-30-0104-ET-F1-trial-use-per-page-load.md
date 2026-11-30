Sent: 2026-11-30 01:04 ET

# F1 (P1) One trial use covers every save in a page load

- **Steps:** fresh guest at 0/10 → drop CB-coffee-warm.png → tick Color balance → Apply (still **0/10**) → Download (**1/10**). Then, all at 1/10: Download again; tick Sharpness + 2× → Apply → Download (`-enhanced-2x.png`); Start over → drop SR-coffee-dark.png → Shadow remove → Apply → Download.
- **After 3 reloads:** still 1/10. Drop CL-coffee-flat.png → Clarity → Apply → 1/10. Then **Download → 2/10**.
- **Expected (owner rule):** 1 use per new result saved; the same result again is free.
- **Root cause (code):** DownloadButton `toolId: "image-quality-enhancer"` with FileDrop `gateAtDownload`, the same shared gate as #105 (and #41, #84–#86, #103, #104). One fix in the shared gate covers all of them.
- **Evidence:** json/download.json D01–D08, downloads/download-0 … -4.
