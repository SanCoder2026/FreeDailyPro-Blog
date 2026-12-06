Sent: 2026-12-06 11:00 ET

# JS hash comparison — #250 mute-video vs #245–#249

Live `/assets/*.js` downloaded 2026-12-06.


| file | bytes | sha256 | vs siblings |
|---|---:|---|---|
| ffmpegEngine-DH91Xnxx.js | 9738 | cb51f891863a3f2930b44f46e8dba20b9959faa313358df9cb7dbde243e89ae8 | IDENTICAL to #249 |
| ToolPage-ByJS9sYt.js | 1833594 | 1f75e03060139395141377b7bd4f5148f521e2240e6e07b310f49a22dfe498ea | IDENTICAL to #249 |
| uiHelpers-CIEG8x9k.js | 3121 | 835419d73c6a3b25c9f7226650dae6d30e92ce80d6ed70ca18df19e63dcda1ab | IDENTICAL to #249 |
| utils-BLbUCY4d.js | 1699 | 963a8900ac293c2c88f24579f5810c057d7ed8fcc294129f27950290af39ae75 | IDENTICAL to #249 |
| UsageAndUpgradeStrip-BOaWicLM.js | 7295 | 3845bf15a29d5e7f91a3adcc16e8af7fdd16f9bac5f8130a290f2993f20e6d5a | IDENTICAL to #249 |
| MuteVideo-DWDcsNIJ.js | 2397 | d1bbaa8a7dddf18ef0d676e7aa0ee39c8dbbb70906f891998b156ca89f8e2d7c | unique |
| VideoEditTool-NuQ8IGvr.js | 3957 | 5839063e4ee3461d21ad1fd9f986d3149e543567a2e6adb8e6d419360ba5c77b | IDENTICAL to #248 |
| videoEdits-CWDYt8il.js | 4218 | 3a460f68f9e15cfa59df91b0787b4837c06d4f815316fd783da68868075f3b66 | IDENTICAL to #248 |

`planMute` lives in `videoEdits.ts` (chunk `videoEdits-CWDYt8il.js`). The page shell is `VideoEditTool.tsx`. Mute is a thin wrapper: no partial/time-range UI, no numeric fields. Stream-copy when the container can hold the picture (`-c:v copy -an`); otherwise re-encode to MP4.
