Sent: 2026-12-06 10:51 ET

# INSTRUCTIONS — #249 Merge Videos

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed).

Scratch: `/workspace/deep/249-merge-video-work`
Scripts: `scripts/px249-probe.mjs`, `scripts/px249.mjs`
Corpus: `corpus/` (24/30/60 fps MP4, portrait, 640×360 25 fps, WebM, MOV, silent, short, one-frame, fake, not-a-video, plus `corpus/many/one-frame-01.mp4`–`20`)
Source maps in `src/`: `MergeVideo.tsx`, `mergePlan.ts`, `mergeNotes.ts`, `operations.ts`

Live `usage.check`: `tier: "professional"`, limit 10, usageToday 10. Pools appear IP-keyed. Remain 0 was used for every Merge click. The tool correctly refused to encode (`logUsageNow`). Official Download was not taken; keep-min held. No `usage.log` on refused merges.

YouTube `-HjR7V5ceA0` was downloaded for review; the MP4 is omitted from the zip. Frames and slim metadata are included.

Banned-word hits are cited as flags only and are not quoted in chat output.

Typo set is N/A (no numeric text field).

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
