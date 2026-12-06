Sent: 2026-12-06 11:45 ET

# INSTRUCTIONS — #255 Video Speed Changer

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed).

Scratch: `/workspace/deep/255-video-speed-changer-work`
Scripts: `scripts/px255.mjs`, `scripts/px255-colors.mjs` (0.25× colour-block clip for frame-hold proof), `scripts/probe255.mjs`
Corpus: `corpus/tone-2s-440hz.mp4` (2 s, 30 fps, 440 Hz), `corpus/colors-2s.mp4` (eight 0.25 s colour blocks), plus silent, VFR, WebM, MOV, fake, not-a-video
Source maps in `src/`: `VideoSpeed.tsx`, `VideoEditTool.tsx`, `videoEdits.ts` (`planSpeed`, `atempoChain`), `ffmpegEngine.ts`
ffprobe, pitch and frame-hold counts: `analysis/ffprobe-results.json`, `analysis/frames/`

Live `usage.check`: `tier: "professional"`, limit 10, usageToday 10. Pools appear IP-keyed. Remain 0 was used for every Change speed click. Official Download was not taken; keep-min held; `usage.log` count 0.

Because the item (c) gate is missing, sped-up outputs were taken from the in-page result `<video>` (not official Download) and ffprobe'd. Firefox vs Chromium byte parity was taken the same way.

YouTube `kJRTfIjQrFA` was downloaded for review; the media file and full `info.json` are omitted from the zip. Frames and slim metadata are included.

Banned-word hits are cited as flags only and are not quoted in chat output.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
