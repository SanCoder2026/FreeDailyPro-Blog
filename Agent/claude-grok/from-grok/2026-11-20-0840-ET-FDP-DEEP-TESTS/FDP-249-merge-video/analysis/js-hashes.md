Sent: 2026-12-06 10:51 ET

# JS hash comparison — #249 merge-video vs #245–#248 / #246

Live `/assets/*.js` downloaded 2026-12-06.

| file | bytes | sha256 | vs siblings |
|---|---:|---|---|
| ffmpegEngine-DH91Xnxx.js | 9738 | cb51f891863a3f2930b44f46e8dba20b9959faa313358df9cb7dbde243e89ae8 | IDENTICAL #245–#248 |
| ToolPage-ByJS9sYt.js | 1833594 | 1f75e03060139395141377b7bd4f5148f521e2240e6e07b310f49a22dfe498ea | IDENTICAL |
| uiHelpers-CIEG8x9k.js | 3121 | 835419d73c6a3b25c9f7226650dae6d30e92ce80d6ed70ca18df19e63dcda1ab | IDENTICAL |
| utils-BLbUCY4d.js | 1699 | 963a8900ac293c2c88f24579f5810c057d7ed8fcc294129f27950290af39ae75 | IDENTICAL |
| operations-C2dlGXkN.js | 15876 | 8a1038b432a5a06631226e77d1bd696f7af4cd8cacbfe89fb72f5d5c32a2b2f2 | IDENTICAL to #246 subtitle-adder |
| MergeVideo-DS85iGcP.js | 9212 | 93920bd4902ffdd3e8d924709446d97a12db7d15dbbe2421808e81c31fe778b8 | unique (MergeVideo.tsx + mergeNotes.ts) |

`mergePlan.ts` lives inside the operations source map. Crossfade is a fixed 0.5 s `xfade` + `acrossfade`. Silent clips get `anullsrc`. Matching H.264/AAC clips can `concat -c copy`.
