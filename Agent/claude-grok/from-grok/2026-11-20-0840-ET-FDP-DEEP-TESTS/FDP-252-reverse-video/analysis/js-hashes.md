Sent: 2026-12-06 11:18 ET

# JS hash comparison — #252 reverse-video vs #248/#250/#251

Live `/assets/*.js` downloaded 2026-12-06.


| file | bytes | sha256 | vs siblings |
|---|---:|---|---|
| ffmpegEngine-DH91Xnxx.js | 9738 | cb51f891863a3f2930b44f46e8dba20b9959faa313358df9cb7dbde243e89ae8 | IDENTICAL #250; IDENTICAL #248; IDENTICAL #251 |
| ToolPage-ByJS9sYt.js | 1833594 | 1f75e03060139395141377b7bd4f5148f521e2240e6e07b310f49a22dfe498ea | IDENTICAL #250; IDENTICAL #248; IDENTICAL #251 |
| uiHelpers-CIEG8x9k.js | 3121 | 835419d73c6a3b25c9f7226650dae6d30e92ce80d6ed70ca18df19e63dcda1ab | IDENTICAL #250; IDENTICAL #248; IDENTICAL #251 |
| utils-BLbUCY4d.js | 1699 | 963a8900ac293c2c88f24579f5810c057d7ed8fcc294129f27950290af39ae75 | IDENTICAL #250; IDENTICAL #248; IDENTICAL #251 |
| UsageAndUpgradeStrip-BOaWicLM.js | 7295 | 3845bf15a29d5e7f91a3adcc16e8af7fdd16f9bac5f8130a290f2993f20e6d5a | IDENTICAL #250; IDENTICAL #248; IDENTICAL #251 |
| videoEdits-CWDYt8il.js | 4218 | 3a460f68f9e15cfa59df91b0787b4837c06d4f815316fd783da68868075f3b66 | IDENTICAL #250; IDENTICAL #248; IDENTICAL #251 |
| VideoEditTool-NuQ8IGvr.js | 3957 | 5839063e4ee3461d21ad1fd9f986d3149e543567a2e6adb8e6d419360ba5c77b | IDENTICAL #250; IDENTICAL #248; not in #251 |
| ReverseVideo-TzjI29XN.js | 2667 | 6ac377aec2f1c31675c8c2308a3b841f21038c0f1ad29fa701897c51a44815f6 | not in #250; not in #248; not in #251 |

This page uses the `VideoEditTool` shell (`VideoEditTool-NuQ8IGvr.js`) plus `planReverse` in `videoEdits.ts`. Unique wrapper: `ReverseVideo.tsx`. `VideoEditTool.run()` does not call `logUsageNow()`. `FileDropZone` is `gateAtDownload`.
