Sent: 2026-12-06 12:13 ET

# JS hashes — #259 Audio to Subtitles

| Bundle | sha256 | bytes | Notes |
|---|---|---|---|
| AudioToSubtitles-l4-neGEV.js | 1fd665efee80274262a1718742eb55b4eb4b1aef4fd741104d12c878e9fd8949 | 22930 | Own shell (`AudioToSubtitles.tsx` + whisper worker, segmenter, subtitleFormat, audioPrep, transcript, docx) |
| serverTranscribe-Drikju6n.js | 9adf3c10671a918428a83e52a3867891a76396b975ecd477cd0601193a9c39c8 | 3039 | Optional higher-accuracy path (`/api/ai/transcribe-status` and `/api/ai/transcribe`). Hidden unless status returns `available: true`. Live status was 404, so the panel stayed hidden. |
| UsageAndUpgradeStrip-B8cemqQF.js | 26799ba4f420fe5ad3a25138360c5ad554db370d33baac167abf1577e25cfb78 | 7295 | IDENTICAL to #255–#258 |
| ToolPage-CA7fde-K.js | 6e9f5d9ea825dec0ca37ee5a5c6ab61efc885359773c67bace75cdd2ff3102f2 | 1833594 | IDENTICAL to #255–#258 |

Not VideoEditTool and not useMediaJob. `run()` and `runServer()` both call `logUsageNow()` and return if not allowed, before decode / model load / `transcribeOnServer`. File drop uses `deferUsageLog`.
