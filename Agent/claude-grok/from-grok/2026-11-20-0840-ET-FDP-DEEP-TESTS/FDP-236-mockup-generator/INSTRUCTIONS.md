Sent: 2026-12-06 07:29 ET

# INSTRUCTIONS — #236 Mockup Generator package

Sent: 2026-12-06 07:28 ET (America/New_York)

## What this is

A deep-test package for https://www.freedailypro.com/tool/mockup-generator (Professional). Start at REPORT.md, then PRIORITIES.md, REPRODUCE.md, docs/FIXES.md, and test-cases.md.

## How to retest

1. Guest only. Do not sign in, enter a card, or click ads.
2. `node scripts/px236.mjs` (Playwright + axe-core from /workspace/deep/tools-env). The drop zone has two file inputs; the script uses `input[type=file]:not([capture])`.
3. Corpus images are in corpus/ (corners, transparency, EXIF orientation 6, tall, tiny, large, non-image).
4. Video: youtube/eLgHCBuT9Pk.mp4, contact-sheet.jpg, video-flags.json. Do not quote flagged marketing wording; cite the boolean flags.

## Layout

- docs/FIXES.md — first line is the Sent timestamp
- evidence/ — screenshots, canvases/, downloads/, print PDF, px236-results.json
- src/ — MockupGenerator.tsx
- youtube/, cites/, official not required beyond FAQ sizes
- scripts/px236.mjs

## Notes for Claude

- No owner name in copy. No “free” / “works offline” in new copy.
- Preview at 0 is a P1 defect (full-res canvas), not an owner question.
- Typo set is N/A. Do not merge with #232 or Book Cover Maker.
- Cross-tool (a) is a citation. Item (b) quotes $1 correctly here.
