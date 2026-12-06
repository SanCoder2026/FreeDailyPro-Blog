Sent: 2026-12-06 10:03 ET

# INSTRUCTIONS — #244 Add Text & Logo to Video package

This zip is a guest-only deep test of https://www.freedailypro.com/tool/add-text-to-video (2026-12-06). Live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month. Page title/H1: Add Text & Logo to Video.

## Read first

- docs/FIXES.md — defects, 22-check table, and CLAUDE MUST. First line is the Sent timestamp (America/New_York).
- REPORT.md — intent, why, outcomes.
- PRIORITIES.md — P1 / P2 ranking.
- REPRODUCE.md — exact steps and hashes.
- test-cases.md — rerunnable cases T01–T22.

## Evidence

- evidence/*.png — desktop, convert-at-0, download-at-0, CJK, fake.mp4, sticky Reset, typo, mobile 320/360/390, /es, Firefox, payment prompt (email only, not submitted), official-hunt4-open, Unicode/emoji/XSS/logo previews.
- evidence/playwright-print-at0.pdf — print guard (b) at remain 0.
- evidence/videos/ — isolated and remain-0 MP4s (default, meme, timing, colour, position, wrap, scripts, emoji, XSS, logo, rotation, typo, Firefox).
- evidence/frames/ — sampled frames used to confirm timing, wrap, and ink.
- analysis/js-hashes.json, analysis/video-inspect.json, analysis/print-guard-snippet.txt.
- now/px244-results.json, now/probe.json.
- corpus/ — fixtures used.
- src/ — AddTextToVideo.tsx, OverlayEditor.tsx, overlay.ts, overlayRender.ts, scriptFonts.ts and related, from the live sourcemap.
- scripts/px244.mjs, px244-probe.mjs, inspect-videos.py.

## Retest

Use a fresh guest profile. Prefer waiting for processing to start before treating a leftover “Overlays added” toast as success. Re-check remain on `f3e2fdb3-…` before any official Download; keep at least 3 uses. Max 5 hunt contexts. No Admin, no cards, no ads, no posting.

## Language

Write “Professional Tools” and “trial uses” only. Cite banned-word flags; do not quote them. No owner name in new files.
