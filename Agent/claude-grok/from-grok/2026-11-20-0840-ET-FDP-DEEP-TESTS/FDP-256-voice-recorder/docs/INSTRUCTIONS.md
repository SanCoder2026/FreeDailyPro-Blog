Sent: 2026-12-06 11:52 ET

# INSTRUCTIONS — #256 Voice Recorder

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed; no real microphone).

Scratch: `/workspace/deep/256-voice-recorder-work`
Scripts: `scripts/px256.mjs`, `scripts/probe256.mjs`
Corpus: `corpus/tone-440hz-48k-stereo-10s.wav` (and a 44.1 kHz mono sibling) for Chromium `--use-file-for-fake-audio-capture`
Source maps in `src/`: `VoiceRecorder.tsx`, `operations.ts` (shared audio helpers; only `convertAudioFormat` is used here), `mediaPermissions.ts`, `MediaPermissionAlert.tsx`, `timeFormat.ts`, `waveform.ts`, `ffmpegEngine.ts`
ffprobe and pitch: `analysis/ffprobe-results.json`
JS hashes vs C17 / #255: `analysis/js-hashes.md`

Live `usage.check`: `tier: "premium"`, limit 2, usageToday 2. Pools appear IP-keyed. Remain 0 was used for every Start/Stop. Official Download and Download as MP3 were not taken; keep-min held; `usage.log` count 0.

Because the item (c) gate is missing, recordings were taken from the in-page `<audio>` element (not official Download) and ffprobe'd. Firefox used fake-media prefs only (no file-for-fake-audio-capture); its tone is the browser default, not 440 Hz.

YouTube `JhCXL31yaIQ` was downloaded for review; the media file and full `info.json` are omitted from the zip. Frames and slim metadata are included.

Banned-word hits are cited as flags only and are not quoted in chat output.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
