Sent: 2026-12-06 11:10 ET

# JS hash comparison — #251 reframe-video vs #245 / #248 / #250

Live `/assets/*.js` downloaded 2026-12-06.

| file | bytes | sha256 | vs siblings |
|---|---:|---|---|
| ffmpegEngine-DH91Xnxx.js | 9738 | cb51f891863a3f2930b44f46e8dba20b9959faa313358df9cb7dbde243e89ae8 | IDENTICAL #245, #248, #250 |
| ToolPage-ByJS9sYt.js | 1833594 | 1f75e03060139395141377b7bd4f5148f521e2240e6e07b310f49a22dfe498ea | IDENTICAL #245–#250 |
| uiHelpers-CIEG8x9k.js | 3121 | 835419d73c6a3b25c9f7226650dae6d30e92ce80d6ed70ca18df19e63dcda1ab | IDENTICAL |
| utils-BLbUCY4d.js | 1699 | 963a8900ac293c2c88f24579f5810c057d7ed8fcc294129f27950290af39ae75 | IDENTICAL |
| UsageAndUpgradeStrip-BOaWicLM.js | 7295 | 3845bf15a29d5e7f91a3adcc16e8af7fdd16f9bac5f8130a290f2993f20e6d5a | IDENTICAL |
| videoEdits-CWDYt8il.js | 4218 | 3a460f68f9e15cfa59df91b0787b4837c06d4f815316fd783da68868075f3b66 | IDENTICAL #245, #248, #250 |
| VideoEditTool-NuQ8IGvr.js | — | — | NOT used on this page (unlike #248 / #250) |
| reframe-7qvxdBee.js | 2676 | d618c20ce405ca8bb237981b3598e732627f7971beccd7c970e6a2562b0d3dfe | IDENTICAL to #245 Video Studio |
| ReframePanel-sbxf_dky.js | 6039 | 91c02b8a829f973ad4d1615c620d49379da574773c59f8eff223622bf32f2ac7 | IDENTICAL to #245 |
| CropBox-DOn5H6iy.js | 1623 | da5c4344c7dd784fee64d6f5b066c0aa5354a8e5a6ea859edd86d98028b980d8 | IDENTICAL to #245 |
| cropMath-BmlooQIa.js | 704 | 37cc41617839c1e79a692e40e0a50d5cce7888c87bcbe6843b55f8256156bbf5 | IDENTICAL to #245 |
| media-74oVfq-v.js | 1878 | 1be279e97a7d1e2535f7f5a603bd64a4538881aecd17c8d2a767e0f8db3f4fdd | IDENTICAL to #245 (`useMediaJob`) |
| ReframeVideo-r621SN7a.js | 4826 | f9747575f575198aed4d57563986898b47bf51faf49c1a0e11bc0889260330c6 | unique (tool page wrapper) |

The dedicated page is `ReframeVideo.tsx` plus the shared Studio reframe suite (`reframe.ts`, `ReframePanel.tsx`, `CropBox`, `cropMath`, `useMediaJob`). It is not the `VideoEditTool` shell. `useMediaJob.run()` does not call `logUsageNow()`. `FileDropZone` is `gateAtDownload`. Output is always a re-encoded MP4 (`libx264 veryfast CRF 21`, `setsar=1`, `format=yuv420p`, optional audio via `mp4AudioArgs`).
