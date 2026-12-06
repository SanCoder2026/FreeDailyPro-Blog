Sent: 2026-12-06 09:51 ET

# INSTRUCTIONS — #243 Video to Images (Frames) package

This zip is a guest-only deep test of https://www.freedailypro.com/tool/video-to-frames (2026-12-06). Live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month. Page title/H1: Video to Images (Frames).

## Read first

- docs/FIXES.md — defects, 22-check table, and CLAUDE MUST. First line is the Sent timestamp (America/New_York).
- REPORT.md — intent, why, outcomes.
- PRIORITIES.md — P1 / P2 ranking.
- REPRODUCE.md — exact steps and hashes.
- test-cases.md — rerunnable cases T01–T19.

## Evidence

- evidence/*.png — desktop, convert-at-0, download-at-0, fake.mp4, sticky Reset, typo, mobile 320/360/390, /es, Firefox, payment prompt (email only, not submitted), official-hunt4 open/after, known-device-open.
- evidence/playwright-print-at0.pdf — print guard (b) at remain 0.
- evidence/zips/ — isolated and product ZIPs (default, every-frame, from-length, jpg, mov, webm, odd, rotation, vfr, typo, mobile-390, Firefox).
- evidence/downloads/official-hunt4/ — official Download and re-download files (32,653 bytes).
- official/official-default.zip — in-page blob grabbed before the official click (3,642 bytes).
- analysis/js-hashes.json, analysis/zip-inspect.json, analysis/print-guard-snippet.txt.
- now/px243-results.json, now/px243-gaps.json.
- corpus/ — fixtures used.
- src/VideoToFrames.tsx, src/FramesTool.tsx, src/gifOps.ts — from the live sourcemap.
- scripts/px243.mjs, px243-gaps.mjs, inspect-zips.py.

## Retest

Use a fresh guest profile. Prefer `scripts/px243-gaps.mjs` wait logic (processing must start before a leftover toast can count as success). Hunt-4 device `f3e2fdb3-…` had remain 9 after this run; keep at least 3 uses. Do not spend `eb1b6bf0-…` (already at 0). Max 5 hunt contexts. No Admin, no cards, no ads, no posting.

## Language

Write “Professional Tools” and “trial uses” only. Cite banned-word flags; do not quote them. No owner name in new files.
