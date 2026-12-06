Sent: 2026-12-06 12:49 ET

# What Background Noise Remover actually does

Own shell `NoiseRemover` (`NoiseRemover-CgqLf24Q.js`) plus shared `ffmpegEngine-DH91Xnxx.js` (byte-identical to #260–#264) and `operations.ts` (`removeAudioNoise`). Measurement helpers live in `noise-DlTLMK2Q.js` and run through the Web Audio API (`AudioContext.decodeAudioData`) in the tab. Not VideoEditTool, not useMediaJob, not a server denoise API.

Two filters, chosen by chip:

- Light / Standard / Aggressive: ffmpeg `afftdn=nr={12|20|35}:nf={measured floor + offset}`. Offsets are +8 / +13 / +20 dB, clamped to -80..-20. Spectral subtraction for a steady noise floor.
- Voice (AI): GET `/models/rnnoise-voice.rnnn` (~300 KB, same origin, no audio in the request), written into the ffmpeg FS as `voice.rnnn`, then `aresample=48000,arnndn=m=voice.rnnn:mix=1`. RNNoise, on-device.

Default chip is Standard. Output format follows the source (`stepOutputFormat` / `sameFormat`). Drop zone is `accept="audio/*"`, `maxSize={500}`, `gateAtDownload`. There is no typable number field and no video input.

`Remove Noise` starts `loadFFmpeg` and does **not** call `logUsageNow()`. After a run, a line reports the dB drop in the quietest 10% of the file (Web Audio, before vs after). The English About, tip, FAQ, Details/Privacy, and blog are unusually honest: this is not Krisp / Adobe Podcast Enhance; Voice is a small speech model and is not for music; the audio never leaves the device.
