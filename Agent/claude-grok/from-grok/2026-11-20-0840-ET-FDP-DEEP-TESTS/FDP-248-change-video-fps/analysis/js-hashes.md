Sent: 2026-12-06 10:44 ET

# JS hash comparison — #248 change-video-fps vs #245 / #247

Live `/assets/*.js` downloaded 2026-12-06.

| file | bytes | sha256 | vs siblings |
|---|---:|---|---|
| ffmpegEngine-DH91Xnxx.js | 9738 | cb51f891863a3f2930b44f46e8dba20b9959faa313358df9cb7dbde243e89ae8 | IDENTICAL #245/#247 |
| ToolPage-ByJS9sYt.js | 1833594 | 1f75e03060139395141377b7bd4f5148f521e2240e6e07b310f49a22dfe498ea | IDENTICAL #245/#247 |
| uiHelpers-CIEG8x9k.js | 3121 | 835419d73c6a3b25c9f7226650dae6d30e92ce80d6ed70ca18df19e63dcda1ab | IDENTICAL |
| utils-BLbUCY4d.js | 1699 | 963a8900ac293c2c88f24579f5810c057d7ed8fcc294129f27950290af39ae75 | IDENTICAL |
| videoEdits-CWDYt8il.js | 4218 | 3a460f68f9e15cfa59df91b0787b4837c06d4f815316fd783da68868075f3b66 | IDENTICAL to #245 Video Studio |
| VideoEditTool-NuQ8IGvr.js | 3957 | 5839063e4ee3461d21ad1fd9f986d3149e543567a2e6adb8e6d419360ba5c77b | Shared video-edit shell (mute/rotate/speed family) |
| gifOps-hCmYcrIG.js | 6385 | 5324b0a23615e5fe11cd69a077fe5317b22cfbf5e8efb6f2f8f2d12d05ad7d7e | Shared; exports `FPS_CHOICES` and `fpsFilter` |
| ChangeVideoFps-C1obHmiA.js | 2751 | 2dc3824ba985dfc2c7c81848955ffed8f817b9343271c94186d56e6ea65e0963 | unique wrapper (36-line source) |

`fpsFilter(target)` returns `fps=${target}` (drop/duplicate, not `minterpolate`). Guard: target must be 1–120, but the UI only lists 12, 15, 24, 25, 30, 48, 50, 60.
