Sent: 2026-12-06 09:41 ET

# INSTRUCTIONS — #242 Images to GIF package

This zip is a guest-only deep test of https://www.freedailypro.com/tool/images-to-gif (2026-12-06). Live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month.

## Read first

- docs/FIXES.md — defects, 22-check table, CLAUDE MUST, and the required “Carried from addendum-2” #220 row. First line is the Sent timestamp (America/New_York).
- REPORT.md — intent, why, outcomes.
- PRIORITIES.md — P1 / P2 ranking.
- REPRODUCE.md — exact steps and hashes.
- test-cases.md — rerunnable cases T01–T20.

## Evidence

- evidence/*.png — desktop, convert-at-0, download-at-0, fake.png, sticky Reset, typo, mobile 320/360/390, /es, Firefox, payment prompt (email only, not submitted), known-device-open (remain already 0).
- evidence/playwright-print-at0.pdf — print guard (b) at remain 0.
- evidence/gifs/ — isolated and product GIFs (default, delays, loop, ping-pong, fit/fill, mattes, typo, many55, mobile-390-20, Firefox).
- analysis/js-hashes.json, analysis/gif-inspect.json, analysis/print-guard-snippet.txt.
- now/px242-results.json, now/px242-outputs-rerun.json, now/px242-outputs-gaps.json.
- corpus/ — fixtures used (including many55/).
- src/ImagesToGif.tsx, src/gifOps.ts — from the live sourcemap / shared chunk.
- scripts/px242.mjs, px242-rest.mjs, px242-gaps.mjs, inspect-gifs.py.

## Retest

Use a fresh guest profile. Prefer `scripts/px242-gaps.mjs` wait logic (Download / “GIF size:” only; list thumbs are blob URLs and must not count as success). Check remain on `eb1b6bf0-…` before any official Download; keep at least 3 uses. Max 5 hunt contexts. No Admin, no cards, no ads, no posting.

## Language

Write “Professional Tools” and “trial uses” only. Cite banned-word flags; do not quote them. No owner name in new files.
