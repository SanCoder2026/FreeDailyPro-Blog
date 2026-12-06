Sent: 2026-12-06 12:35 ET

# INSTRUCTIONS — #263 Audio Scrambler

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed).

Scratch: `/workspace/deep/263-audio-scrambler-work`
Scripts: `scripts/px263.mjs`
Source: `live/js/AudioScrambler-CwawUbAs.js`, `operations` `shiftAudioPitch` / `pitchShiftFilters`, `analysis/what-it-does.md`
JS hashes: `analysis/js-hashes.md`
Corpus: `corpus/tone-440hz-48k-stereo-5s-minus12db.wav` (5 s, 48 kHz stereo, 960,078 bytes)

The Orchestrator rule of 12:00 was followed for the usage endpoint: no direct curl or script calls to `usage.check` or `usage.log`, and no deviceId experiments. Only the page’s own requests during normal browser use were observed (device IDs were redacted from saved logs).

Spend-no-uses rule: a file was dropped and Disguise Voice was clicked only after the strip in that exact context read 0 remaining (Chromium and Firefox). Drop itself does not call `usage.log` (unlike #262). Preview 8 s was not clicked. Official Download was not taken. Uses spent: 0. No disguised blob was saved (result held back).

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
