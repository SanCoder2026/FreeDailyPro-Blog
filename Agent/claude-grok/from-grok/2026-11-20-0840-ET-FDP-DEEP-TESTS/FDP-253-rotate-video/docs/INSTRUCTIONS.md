Sent: 2026-12-06 11:26 ET

# INSTRUCTIONS — #253 Rotate Video

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed).

Scratch: `/workspace/deep/253-rotate-video-work`
Scripts: `scripts/px253.mjs`
Corpus: `corpus/` (corners 320×240 with TL red / TR green / BL blue / BR yellow and 440 Hz audio, odd 321×241 yuv444p, silent, short, WebM, MOV, 24/30/60 fps, fake, not-a-video)
Source maps in `src/`: `RotateVideo.tsx`, `VideoEditTool.tsx`, `videoEdits.ts` (`planRotate`), `ffmpegEngine.ts`
ffprobe, Display Matrix, and corner checks: `analysis/ffprobe-results.json`, `analysis/corners.json`, `analysis/frames/`

Live `usage.check`: `tier: "professional"`, limit 10, usageToday 10. Pools appear IP-keyed. Remain 0 was used for every Apply click. Official Download was not taken; keep-min held; `usage.log` count 0.

Because the item (c) gate is missing, rotated outputs were captured from the in-page player (not from official Download) and ffprobe'd. Corner colours were taken from both autorotate and `-noautorotate` decodes. Firefox vs Chromium byte parity was taken the same way.

YouTube `3XvQdeZuFR0` was downloaded for review; the media files and full `info.json` are omitted from the zip. Frames and slim metadata are included.

Banned-word hits are cited as flags only and are not quoted in chat output.

Typo set is N/A (no numeric text field).

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`. The second copy in the #252 zip was not intentional.

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
