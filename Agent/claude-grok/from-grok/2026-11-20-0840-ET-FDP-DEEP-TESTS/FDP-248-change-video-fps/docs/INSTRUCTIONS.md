Sent: 2026-12-06 10:44 ET

# INSTRUCTIONS — #248 Change Video Frame Rate

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed).

Scratch: `/workspace/deep/248-change-video-fps-work`
Script: `scripts/px248-probe.mjs`, `scripts/px248.mjs`
Corpus: `corpus/` (24/30/60 fps sources with audio, 10 fps color clip, silent 10 fps, VFR 2 s, 3-frame 30 fps, fake.mp4, not-a-video.txt)
Source maps in `src/`: `ChangeVideoFps.tsx`, `VideoEditTool.tsx`, `videoEdits.ts`, `gifOps.ts`

Live `usage.check`: `tier: "professional"`, limit 10, usageToday 10 on every device id tried (Chromium and Firefox). Pools appear IP-keyed. Remain 0 was used for every generate. Official Download was not taken; keep-min held. `usage.log` did not fire on Change frame rate.

Result bytes were taken from the in-page `<video>` blob URL (Download is gated). Firefox 30→24 matches Chromium byte-for-byte.

Banned-word hits are cited as flags only and are not quoted in chat output.

The typo set is N/A on a number field (there isn’t one). Custom 23.976 / 29.97 / 1 / 120 / 0 were attempted against the select and cannot be set.

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
