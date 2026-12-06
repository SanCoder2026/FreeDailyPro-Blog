Sent: 2026-12-06 12:13 ET

# INSTRUCTIONS — #259 Audio to Subtitles

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed).

Scratch: `/workspace/deep/259-audio-to-subtitles-work`
Scripts: `scripts/px259.mjs`, `scripts/probe259.mjs`, `scripts/subtitleFormat-test.mjs`
Source: `src/AudioToSubtitles.tsx`, `audioPrep.ts`, `subtitleFormat.ts`, `serverTranscribe.ts`, and related helpers
JS hashes: `analysis/js-hashes.md`
Corpus: `corpus/tone-440hz-2s.wav` (2 s, 440 Hz, used only to attach a file)

The Orchestrator rule of 12:00 was followed for the usage endpoint: no direct curl or script calls to `usage.check` or `usage.log`, and no deviceId experiments. Only the page’s own requests during normal browser use were observed (device IDs were redacted from saved logs). `/api/ai/transcribe` was not called by us.

One use was spent by mistake: a Firefox retry that force-clicked the exact Transcribe button ran in a context that was not at the exhausted cap (the strip then showed 9 remaining). `usage.log` returned 200, the tone file was decoded, and the page toasted “No speech found in this file.” No transcript or SRT/VTT was produced. The Chromium remain-0 path did not log a use. No further Transcribe clicks were made.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
