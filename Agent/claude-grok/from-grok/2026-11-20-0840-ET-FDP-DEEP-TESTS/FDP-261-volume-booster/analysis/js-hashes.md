Sent: 2026-12-06 12:25 ET

# JS hashes (live) — #261 Volume Booster

```
d53971b4ade1b84c79137023d20feffa3846db39bee9b5291c8acc2197fd3566  VolumeBooster-C-GHBvAV.js  7148
cb51f891863a3f2930b44f46e8dba20b9959faa313358df9cb7dbde243e89ae8  ffmpegEngine-DH91Xnxx.js  9738
61917015d04c551c747264dbc3c4cbb0954b9088da217fd5ad6390a30de3329c  operations-DLxdtd8A.js  16166
26799ba4f420fe5ad3a25138360c5ad554db370d33baac167abf1577e25cfb78  UsageAndUpgradeStrip-B8cemqQF.js  7295
6e9f5d9ea825dec0ca37ee5a5c6ab61efc885359773c67bace75cdd2ff3102f2  ToolPage-CA7fde-K.js  1833594  (omitted from zip)
```

`ffmpegEngine-DH91Xnxx.js` and `operations-DLxdtd8A.js` are byte-identical to #260 (and the ffmpegEngine hash matches #245 / #255 / #256).
Usage strip and ToolPage match #255–#260.
Shell is own component `VolumeBooster.tsx`, not VideoEditTool and not useMediaJob.
The process function (`K` / Change volume) does not call `logUsageNow()`. FileDropZone uses `gateAtDownload`.
