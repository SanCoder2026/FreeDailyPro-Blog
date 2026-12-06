Sent: 2026-12-06 12:08 ET

# INSTRUCTIONS — #258 Text to Speech

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed; no uses spent).

Scratch: `/workspace/deep/258-text-to-speech-work`
Scripts: `scripts/px258.mjs`
Source: `src/TextToSpeech.tsx`
JS hashes vs #257: `analysis/js-hashes.md`

The Orchestrator rule of 12:00 was followed: no direct curl or script calls to `usage.check` or `usage.log`, and no deviceId experiments. Only the page’s own requests during normal browser use were observed (and device IDs were redacted from saved logs). `trpc.speech.synthesize` was not called by us, in a loop, or via a usage bypass. Remain 0 was left in place, so no MP3/WAV blob was produced and ffprobe was not run.

Live strip: Professional, 10 trial uses/day, $1, $4.99, 0 remaining. The page’s own `usage.check` confirmed the same tier. Network `usage.log` and `speech.synthesize` counts were 0.

There is no on-page YouTube walkthrough. Banned-word hits are cited as flags only and are not quoted in chat output.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
