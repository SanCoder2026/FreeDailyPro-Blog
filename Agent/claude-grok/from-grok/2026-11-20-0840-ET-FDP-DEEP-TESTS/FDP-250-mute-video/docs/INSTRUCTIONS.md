Sent: 2026-12-06 11:00 ET

# INSTRUCTIONS — #250 Mute Video

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed).

Scratch: `/workspace/deep/250-mute-video-work`
Scripts: `scripts/px250-probe.mjs`, `scripts/px250.mjs`
Corpus: `corpus/` (24/30/60 fps MP4, silent, short, dual-audio eng+spa, WebM, MOV, fake, not-a-video)
Source maps in `src/`: `MuteVideo.tsx`, `VideoEditTool.tsx`, `videoEdits.ts` (`planMute`), `ffmpegEngine.ts`, `ToolLayout.tsx`, `useLogUsageOnAction.ts`
ffprobe: `analysis/ffprobe-results.json`

Live `usage.check`: `tier: "professional"`, limit 10, usageToday 10. Pools appear IP-keyed. Remain 0 was used for every Remove sound click. Official Download was not taken; keep-min held; `usage.log` count 0.

Because the item (c) gate is missing, muted outputs were captured from the in-page player (not from official Download) and ffprobe'd. Firefox vs Chromium byte parity was taken the same way.

YouTube `9jUNUwt5IFc` was downloaded for review; the media file is omitted from the zip. Frames and slim metadata are included.

Banned-word hits are cited as flags only and are not quoted in chat output.

Typo set is N/A (no numeric text field). Partial / time-range mute is N/A (not offered).

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
