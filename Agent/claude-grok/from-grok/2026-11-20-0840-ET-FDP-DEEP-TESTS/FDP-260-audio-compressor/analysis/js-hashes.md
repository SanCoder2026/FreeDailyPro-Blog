Sent: 2026-12-06 12:19 ET

# JS hashes (live) — #260 Audio Compressor

```
1d85d6fd8e0545ff653d901dfe073f778c3f890052e735186663bbc41cfefd35  AudioCompressor-BKqiI5BI.js  9396
cb51f891863a3f2930b44f46e8dba20b9959faa313358df9cb7dbde243e89ae8  ffmpegEngine-DH91Xnxx.js  9738
61917015d04c551c747264dbc3c4cbb0954b9088da217fd5ad6390a30de3329c  operations-DLxdtd8A.js  16166
26799ba4f420fe5ad3a25138360c5ad554db370d33baac167abf1577e25cfb78  UsageAndUpgradeStrip-B8cemqQF.js  7295
6e9f5d9ea825dec0ca37ee5a5c6ab61efc885359773c67bace75cdd2ff3102f2  ToolPage-CA7fde-K.js  1833594  (omitted from zip)
```

`ffmpegEngine-DH91Xnxx.js` is byte-identical to #245 / #255 / #256 (`cb51f891…e89ae8`).
Usage strip and ToolPage match #255–#259.
Shell is own component `AudioCompressor.tsx`, not VideoEditTool and not useMediaJob.
`compress()` does not call `logUsageNow()`. FileDropZone uses `gateAtDownload`.
