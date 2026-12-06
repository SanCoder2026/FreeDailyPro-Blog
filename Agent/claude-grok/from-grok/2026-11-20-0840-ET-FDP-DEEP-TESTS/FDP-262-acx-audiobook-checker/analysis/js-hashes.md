Sent: 2026-12-06 12:31 ET

# JS hashes (live) — #262 ACX Audiobook Checker

```
1530cab0b4f584e721521d64f559d028c9b98ccefdf5dffce5339a6a9ad7c6f9  AcxChecker-CPaN9tz8.js  7331
af0b86e88afc6dde347afd98ff20d7559f4c3aa8e598b63c44c831f5bd90aae2  acxCheck-De7imeX7.js  7429
cb51f891863a3f2930b44f46e8dba20b9959faa313358df9cb7dbde243e89ae8  ffmpegEngine-DH91Xnxx.js  9738
26799ba4f420fe5ad3a25138360c5ad554db370d33baac167abf1577e25cfb78  UsageAndUpgradeStrip-B8cemqQF.js  7295
```

`ffmpegEngine-DH91Xnxx.js` is byte-identical to #245 / #255–#261.
Usage strip and ToolPage match #255–#261.
Shell is own `AcxChecker` plus `acxCheck` (Web Audio `decodeAudioData` + RMS/peak/noise/spacing/MP3 header parse). ffmpeg is used only by “Fix and re-check,” not by the initial check.
Drop uses `deferUsageLog` and then `logUsageNow()` AFTER `L(file)` (decode + measure). If `logUsageNow()` returns false, the file is cleared and the table is not shown.
