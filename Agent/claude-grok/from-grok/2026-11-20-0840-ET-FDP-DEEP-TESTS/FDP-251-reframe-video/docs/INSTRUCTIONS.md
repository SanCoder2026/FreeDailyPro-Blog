Sent: 2026-12-06 11:10 ET

# INSTRUCTIONS — #251 Reframe & Resize Video

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed).

Scratch: `/workspace/deep/251-reframe-video-work`
Scripts: `scripts/px251-probe.mjs`, `scripts/px251.mjs` (first pass: typo, item (c), 9:16 / 1:1 / 16:9 / 4:5), `scripts/px251-rest.mjs` (odd custom, size caps, fake, silent, Reset, locales, mobile, Firefox)
Corpus: `corpus/` (24/30 fps landscape, portrait 240×320, wide 640×360 25 fps, odd 321×241 yuv444p, silent, fake, not-a-video)
Source maps in `src/`: `ReframeVideo.tsx`, `ReframePanel.tsx`, `reframe.ts`, `cropMath.ts`, `CropBox.tsx`, `media.ts` (`useMediaJob`), `ffmpegEngine.ts`
ffprobe: `analysis/ffprobe-results.json`
JS hashes: `analysis/js-hashes.md`

Live `usage.check`: `tier: "professional"`, limit 10, usageToday 10. Pools appear IP-keyed. Remain 0 was used for every Reframe click. Official Download was not taken; keep-min held; `usage.log` count 0. A parallel counter-keying check was running on another track; no uses were spent here.

Because the item (c) gate is missing, outputs were captured from the in-page player (not from official Download) and ffprobe'd. Firefox vs Chromium byte parity was taken the same way.

There is no YouTube walkthrough on this page.

Banned-word hits are cited as flags only and are not quoted in chat output.

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
