Sent: 2026-12-06 12:43 ET

# What Extract Audio does

Own shell `ExtractAudio` (`ExtractAudio-Cv4StyT9.js`) plus shared `ffmpegEngine-DH91Xnxx.js` (byte-identical to #260–#263) and `operations.ts` (`extractAudioFromVideo`, `extractCodec`).

Not VideoEditTool, not useMediaJob. FileDropZone is `gateAtDownload`, `accept="video/*"`, `maxSize={500}` (also `maxSizeMb:500` on the ZIP path). Drop attaches the file, rejects audio-looking names, and runs a container sniff (`containers-CEblVBL8.js`, no ffmpeg, no `usage.log`) so a silent video can show “This video has no audio track… Nothing was used from your trial.” and disable Extract Audio as soon as it loads. For containers the sniff cannot judge, the same message appears when Extract Audio is pressed (`NoAudioTrackError` after `probeMedia`).

Extract Audio (async `de`) starts `loadFFmpeg` and does **not** call `logUsageNow()`. Output is held at remain 0; the Download control is labeled with the format and sits next to a Day-Pass gate. Batch (`Several videos (ZIP)`) uses BatchRunner: “Each finished file counts as one use, taken when you download.”

Save as (`EXTRACT_FORMATS`):
- MP3 (variable quality, smaller for speech) — default on the parent page; FAQ: VBR level 2, speech often near 95 kbps
- MP3 128 kbps, MP3 192 kbps — fixed CBR via `-b:a`
- WAV (uncompressed), M4A (AAC), OGG, FLAC — high quality setting
- Original audio (no re-encode, instant) — `-c:a copy` when `acodec` is aac→m4a, mp3, opus, vorbis→ogg, flac; otherwise falls back to MP3 and toasts that it could not be copied as a plain file

Pair landings (`useConverterPair`) open the same shell with the target format pre-chosen (and default “original” when the route is intermediate). Time range is a checkbox plus a slider and typable Start/End (`TimeRangeFields`, `parseMinSec`). Only the first audio track is mapped (`-map 0:a:0 -vn`).
