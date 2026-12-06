Sent: 2026-12-06 11:35 ET

# INSTRUCTIONS — #254 Trim & Cut

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed).

Scratch: `/workspace/deep/254-trim-video-work`
Scripts: `scripts/px254.mjs`, `scripts/px254-recover.mjs` (unique names for the Fast and WebM blobs after a shared filename overwrite)
Corpus: `corpus/color-gop2s-8s.mp4` (8 s, 30 fps, I-frames every 2 s, 1 s colour + tone blocks), plus silent, short 3-frame, VFR, WebM, MOV, fake, not-a-video
Source maps in `src/`: `TrimVideo.tsx`, `operations.ts` (`trimVideoSegment`, `mergeVideos`), `timeParse.ts`, `trimTimeline.ts`
ffprobe, first-frame colours and audio Hz: `analysis/ffprobe-results.json`, `analysis/frames/`

Live `usage.check`: `tier: "professional"`, limit 10, usageToday 10. Pools appear IP-keyed. Remain 0 was used for every Trim All / Merge click. Official Download was not taken; keep-min held; `usage.log` count 0.

Because the item (c) gate is missing, trimmed outputs were taken from DownloadButton React props (in-page blobs, not official Download) and ffprobe'd. Firefox vs Chromium byte parity was taken the same way.

YouTube `0MNpfjMKweo` was downloaded for review; the media file and full `info.json` are omitted from the zip. Frames and slim metadata are included.

Banned-word hits are cited as flags only and are not quoted in chat output.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
