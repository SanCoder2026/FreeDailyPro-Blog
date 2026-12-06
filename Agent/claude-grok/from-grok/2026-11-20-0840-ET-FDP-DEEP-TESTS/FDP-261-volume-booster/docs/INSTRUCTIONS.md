Sent: 2026-12-06 12:25 ET

# INSTRUCTIONS — #261 Volume Booster

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed).

Scratch: `/workspace/deep/261-volume-booster-work`
Scripts: `scripts/px261.mjs`
Source: `src/operations.ts`, `src/ffmpegEngine.ts`, `live/js/VolumeBooster-C-GHBvAV.js` (and a pretty-printed copy under `src/`)
JS hashes: `analysis/js-hashes.md`
Corpus: `corpus/tone-440hz-48k-stereo-5s-minus12db.wav` (5 s, 48 kHz stereo, peak −33.1 dB, 960,078 bytes)

The Orchestrator rule of 12:00 was followed for the usage endpoint: no direct curl or script calls to `usage.check` or `usage.log`, and no deviceId experiments. Only the page’s own requests during normal browser use were observed (device IDs were redacted from saved logs).

Spend-no-uses rule: Change volume was clicked only after the strip in that exact context read 0 remaining (Chromium and Firefox). Uses spent: 0. Official Download was not taken (keep-min). `evidence/audio/before-original.wav` is the Before player blob (byte-identical to the corpus file), not the held-back After result.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
