Sent: 2026-12-06 10:38 ET

# INSTRUCTIONS — #247 Add Audio to Video

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed).

Scratch: `/workspace/deep/247-add-audio-to-video-work`
Scripts: `scripts/px247-probe.mjs`, `scripts/px247.mjs`, `scripts/px247-typo-sections.mjs`, `scripts/px247-gaps.mjs`
Corpus: `corpus/` (2 s color H.264+AAC, silent H.264, short mono WAV, long 48 kHz stereo WAV, MP3, M4A, OGG, 32 kHz AAC, 22 kHz MP3, fake audio/video, not-a-video.txt)
Source maps pulled into `src/`: `AddAudioToVideo.tsx`, `AudioPanel.tsx`, `audioMix.ts`, `media.ts`

Live `usage.check`: `tier: "professional"`, limit 10, usageToday 10 on every device id tried (Chromium and Firefox). Pools appear IP-keyed. Remain 0 was used for every generate. Official Download was not taken; keep-min held. `usage.log` did not fire on Make video.

Result bytes were taken from the in-page `<video>` blob URL (Download is gated). Firefox replace matches Chromium replace byte-for-byte.

Banned-word hits are cited as flags only and are not quoted in chat output.

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
