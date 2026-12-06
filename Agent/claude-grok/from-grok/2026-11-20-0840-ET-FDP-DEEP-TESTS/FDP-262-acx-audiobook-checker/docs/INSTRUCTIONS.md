Sent: 2026-12-06 12:31 ET

# INSTRUCTIONS — #262 ACX Audiobook Checker

How this deep test was run (guest only; no Admin, payment, card, or sign-in; ads not clicked; site not changed).

Scratch: `/workspace/deep/262-acx-audiobook-checker-work`
Scripts: `scripts/px262.mjs`
Source: `live/js/AcxChecker-CPaN9tz8.js`, `live/js/acxCheck-De7imeX7.js`, pretty-printed copies under `src/`, `analysis/acx-limits.md`
JS hashes: `analysis/js-hashes.md`
Corpus: `corpus/tone-440hz-48k-stereo-5s-minus12db.wav` (5 s, 48 kHz stereo, 960,078 bytes) — used only to attach a file at remain 0

The Orchestrator rule of 12:00 was followed for the usage endpoint: no direct curl or script calls to `usage.check` or `usage.log`, and no deviceId experiments. Only the page’s own requests during normal browser use were observed (device IDs were redacted from saved logs).

Spend-no-uses rule: the check runs on file drop (`logUsageNow` after analysis). A file was dropped only after the strip in that exact context read 0 remaining (Chromium and Firefox). Uses spent: 0. Fix and official Download were not taken (keep-min). A drop when remain is not 0 would spend a use and was not done.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

Zip is built with Python `zipfile`, one top-level folder, under 20 MB, no owner name in paths.
