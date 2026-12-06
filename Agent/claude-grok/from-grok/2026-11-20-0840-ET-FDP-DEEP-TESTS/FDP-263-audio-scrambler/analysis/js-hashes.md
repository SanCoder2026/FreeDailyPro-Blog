Sent: 2026-12-06 12:35 ET

# JS hashes (live) — #263 Audio Scrambler

```
fa9705048926894f02087360253793a32462eaf6342f22a4da168e6c0a9ed61f  AudioScrambler-CwawUbAs.js  5368
cb51f891863a3f2930b44f46e8dba20b9959faa313358df9cb7dbde243e89ae8  ffmpegEngine-DH91Xnxx.js  9738
61917015d04c551c747264dbc3c4cbb0954b9088da217fd5ad6390a30de3329c  operations-DLxdtd8A.js  16166
26799ba4f420fe5ad3a25138360c5ad554db370d33baac167abf1577e25cfb78  UsageAndUpgradeStrip-B8cemqQF.js  7295
```

`ffmpegEngine` and `operations` are byte-identical to #260/#261.
Shell is own `AudioScrambler` plus `shiftAudioPitch` / `pitchShiftFilters` in operations (`asetrate` + `atempo`, duration preserved, resampled to 44.1 kHz first).
`F()` (Preview 8 s / Disguise Voice) does not call `logUsageNow()`. FileDropZone uses `gateAtDownload`. Drop only sets the file (no usage log).
