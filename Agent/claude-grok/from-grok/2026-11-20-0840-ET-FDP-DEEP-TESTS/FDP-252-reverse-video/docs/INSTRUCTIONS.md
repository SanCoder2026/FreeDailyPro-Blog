Sent: 2026-12-06 11:18 ET

# INSTRUCTIONS — #252 Reverse Video

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed).

Scratch: `/workspace/deep/252-reverse-video-work`
Scripts: `scripts/px252-probe.mjs`, `scripts/px252.mjs`
Corpus: `corpus/` (red-then-blue 2 s with 440 then 880 Hz, 720p green, VFR, silent, short 3-frame, WebM, MOV, 24/30/60 fps, fake, not-a-video)
Source maps in `src/`: `ReverseVideo.tsx`, `VideoEditTool.tsx`, `videoEdits.ts` (`planReverse`), `ffmpegEngine.ts`, `useLogUsageOnAction.ts`
ffprobe and frame/audio checks: `analysis/ffprobe-results.json`, `analysis/results-summary.json`, `analysis/frames/`

Live `usage.check`: `tier: "professional"`, limit 10, usageToday 10. Pools appear IP-keyed. Remain 0 was used for every Reverse click. Official Download was not taken; keep-min held; `usage.log` count 0.

Because the item (c) gate is missing, reversed outputs were captured from the in-page player (not from official Download) and ffprobe'd. First/last frame hashes and PCM frequency / correlation were taken from those blobs. Firefox vs Chromium byte parity was taken the same way.

The duration-cap (“too long”) message was source-reviewed in `planReverse` and checked against FAQ/blog; it was not live-hit. After the gate is added, do not create a huge file just to spend a use on that message.

YouTube `1hAwFEuYcB8` was downloaded for review; the media file and full `info.json` are omitted from the zip. Frames and slim metadata are included.

Banned-word hits are cited as flags only and are not quoted in chat output.

Typo set is N/A (no numeric text field; one 480p checkbox). Boomerang / loop is N/A (not offered; FAQ points to Merge Videos).

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
