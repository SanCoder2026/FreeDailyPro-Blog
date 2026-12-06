Sent: 2026-12-06 12:19 ET

# INSTRUCTIONS — #260 Audio Compressor

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed).

Scratch: `/workspace/deep/260-audio-compressor-work`
Scripts: `scripts/px260.mjs`, `scripts/probe260.mjs`
Source: `src/AudioCompressor.tsx`, `ffmpegEngine.ts`, `operations.ts`, and related helpers
JS hashes: `analysis/js-hashes.md`
Corpus: `corpus/tone-440hz-48k-stereo-5s.wav` (5 s, 48 kHz stereo, 960,078 bytes)

The Orchestrator rule of 12:00 was followed for the usage endpoint: no direct curl or script calls to `usage.check` or `usage.log`, and no deviceId experiments. Only the page’s own requests during normal browser use were observed (device IDs were redacted from saved logs).

Spend-no-uses rule: Compress was clicked only after the strip in that exact context read 0 remaining (Chromium). Firefox loaded at 10 remaining, so Compress was not clicked there. Uses spent: 0. Official Download was not taken (keep-min). The Chromium preview MP3 was saved from the in-page player `blob:` URL after the remain-0 run, not via the official Download button.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
