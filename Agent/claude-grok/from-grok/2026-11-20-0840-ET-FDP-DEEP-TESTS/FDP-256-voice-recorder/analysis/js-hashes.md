Sent: 2026-12-06 11:52 ET

# JS hashes — #256 voice-recorder vs C17 / audio siblings

ffmpegEngine-DH91Xnxx.js sha256 `cb51f891863a3f2930b44f46e8dba20b9959faa313358df9cb7dbde243e89ae8` is IDENTICAL to #245 Video Studio (C17), #255 Video Speed Changer, and the C14/C15 note on #245.

UsageAndUpgradeStrip-B8cemqQF.js sha256 `26799ba4f420fe5ad3a25138360c5ad554db370d33baac167abf1577e25cfb78` and ToolPage-CA7fde-K.js sha256 `6e9f5d9ea825dec0ca37ee5a5c6ab61efc885359773c67bace75cdd2ff3102f2` are IDENTICAL to #255 (newer than #245's UsageAndUpgradeStrip-BOaWicLM / ToolPage-ByJS9sYt).

operations-DLxdtd8A.js is the shared audio operations module (convert, trim, extract, merge) used here only for Download as MP3 (`convertAudioFormat`). VoiceRecorder-DzJVMP0O.js, mediaPermissions-Bds5TGtW.js and MediaPermissionAlert-BPJ_NqWd.js are unique to this capture path (and the shared permission helpers).

- `VoiceRecorder-DzJVMP0O.js` 9811 B sha256 `b498621586ccc0f529868a83132132de38696126c48af9a3ac18fd5c2ae89541`
- `operations-DLxdtd8A.js` 16166 B sha256 `61917015d04c551c747264dbc3c4cbb0954b9088da217fd5ad6390a30de3329c`
- `mediaPermissions-Bds5TGtW.js` 1241 B sha256 `a4528a008787dc008b0313e25543e37dd8a40d87513f9e093adee3805a232800`
- `MediaPermissionAlert-BPJ_NqWd.js` 403 B sha256 `ba0c9a31681b3c2c304834e26cbc591c2d488412ec434504c40f79c7fe24fd63`
- `ffmpegEngine-DH91Xnxx.js` 9738 B sha256 `cb51f891863a3f2930b44f46e8dba20b9959faa313358df9cb7dbde243e89ae8`
- `UsageAndUpgradeStrip-B8cemqQF.js` 7295 B sha256 `26799ba4f420fe5ad3a25138360c5ad554db370d33baac167abf1577e25cfb78`
- `ToolPage-CA7fde-K.js` 1833594 B sha256 `6e9f5d9ea825dec0ca37ee5a5c6ab61efc885359773c67bace75cdd2ff3102f2`
- `timeFormat-Va_Xba1f.js` 453 B sha256 `7c2696de0dfdc10b98983dd0125e7dee1e797b75c53083337eed014d39899d5e`
