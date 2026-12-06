Sent: 2026-12-06 12:04 ET

# INSTRUCTIONS — #257 Text Read Aloud

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed; no uses spent).

Scratch: `/workspace/deep/257-text-read-aloud-work`
Scripts: `scripts/px257.mjs`, `scripts/probe257.mjs`, `scripts/ttsUtils.cjs` (unit tests for chunking and script language)
Source maps in `src/`: `TextReadAloud.tsx`, `ttsUtils.ts`, plus `TextToSpeech-258.tsx` for the C18 compare
JS hashes vs #258: `analysis/js-hashes.md`
Print guard: `analysis/print-PrintGuard.tsx`

Live `usage.check`: `tier: "professional"`, limit 10, usageToday 10. Pools appear IP-keyed. Remain 0 was used for every Speak. A separate playback context rewrote `usage.check` in the page and fulfilled `usage.log` locally (never sent) only to exercise Pause / Resume / Stop and the sentence reader. Network `usage.log` count across all contexts is 0.

Headless Chromium and Firefox have 0 `speechSynthesis` voices. The live no-voices path was recorded as-is. Voice lists were mocked in init scripts for Speak-at-0 and for the playback UI. Utterance-level logging (`window.__ttsLog`) did not attach in the playback context; Pause / Resume / Stop, sentence highlighting, click-to-restart, and edit-to-stop were confirmed from the UI. Script switching and the Chrome 15-second chunker were unit-tested from `ttsUtils.ts`.

There is no on-page YouTube walkthrough. Banned-word hits are cited as flags only and are not quoted in chat output.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
