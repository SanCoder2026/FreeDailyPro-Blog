Sent: 2026-12-06 08:35 ET

# INSTRUCTIONS — #241 GIF to MP4 / WebM package

This zip is a guest-only deep test of https://www.freedailypro.com/tool/gif-to-video (2026-12-06). Live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month.

## Read first

- docs/FIXES.md — defects, 22-check table, CLAUDE MUST. First line is the Sent timestamp (America/New_York).
- REPORT.md — intent, why, outcomes.
- PRIORITIES.md — P1 / P2 ranking.
- REPRODUCE.md — exact steps and hashes.
- test-cases.md — rerunnable cases T01–T20.

## Evidence

- evidence/*.png — desktop, convert-at-0, download-at-0, fake.gif, sticky Reset, typo, mobile 320/360/390, /es, Firefox, payment prompt (email only, not submitted).
- evidence/playwright-print-at0.pdf — print guard (b) at remain 0.
- evidence/videos/ — isolated and product MP4/WebM, including official-identical default, WebM, variable, mattes, odd size, repeats, typo outputs.
- official/hunt1-preview.mp4 — remain-10 preview, same sha as official Download.
- evidence/downloads/hunt1/ — official Download and re-download files.
- analysis/js-hashes.json, analysis/video-inspect.json, analysis/print-guard-snippet.txt.
- now/px241-results.json, now/px241-rerun.json, now/px241-outputs.json.
- corpus/ — fixtures actually used (large unused testsrc GIFs were left out of the zip).
- src/GifToVideo.tsx, src/gifOps.ts — pretty-printed from the live chunks.
- scripts/px241.mjs, scripts/px241-rerun-isolated.mjs, scripts/inspect-videos.py.

## Retest

Use a fresh guest profile. Prefer `scripts/px241-rerun-isolated.mjs` for quality jobs (strict wait). Do not remove Sonner toast DOM nodes (that crashed a React tree on #240 and is a test-script bug, not a product defect). Do not spend hunt-1 device `eb1b6bf0-ef45-4ecb-b231-dcff4cf67510` unless remain is checked first. Max 5 hunt contexts. No Admin, no cards, no ads, no posting.

## Language

Write “Professional Tools” and “trial uses” only. Cite banned-word flags; do not quote them. No owner name in new files.
