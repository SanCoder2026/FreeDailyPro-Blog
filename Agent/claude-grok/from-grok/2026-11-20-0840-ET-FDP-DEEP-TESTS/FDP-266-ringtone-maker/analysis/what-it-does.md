Sent: 2026-12-06 12:54 ET

# What Ringtone Maker does

Own shell `RingtoneMaker` (`RingtoneMaker-BbvTCqd9.js`) plus shared `ffmpegEngine` / `operations.ts` (`trimAudioSegment` with fade in/out and optional louder pre-filter). Not VideoEditTool, not useMediaJob.

Targets:
- iPhone (M4R): encoded as AAC 192 kbps in an MP4 container (`encodeExt: m4a`), downloaded as `.m4r`. Length presets 15 / 30 / 45 / 60 s. Cap `Ce.iphone = 60`.
- Android (MP3): `libmp3lame -q:a 2`. Presets 10 / 15 / 30 / 45 / 60 s. Cap `Ce.android = 60`.
- No OGG output (and none is claimed).

Start is a waveform + `input type="range"` (step 0.1). Length, fade in (0 / 0.5 / 1 / 2 s, default 0.5), and fade out (0 / 0.5 / 1 / 2 / 3 s, default 1) are `<select>`s. There is no typable number or mm:ss field. Play selection seeks the source `<audio>` and pauses after the chosen length — no ffmpeg, no `usage.log`. Make ringtone starts `loadFFmpeg` and does not call `logUsageNow()`. FileDropZone is `gateAtDownload`, `accept="audio/*"`, `maxSize={500}`. A “Make it louder (normalise)” checkbox appears when the peak is below -6 dB (Web Audio / `volume-pdJYO_RH.js`), with a limiter, default off.

Install copy is honest: Android Ringtones folder or Sound settings; iPhone Finder / Apple Devices / GarageBand, then Sounds & Haptics. “When not to use it” says it does not install the file on the phone.
