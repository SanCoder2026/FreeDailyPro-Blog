Sent: 2026-12-06 07:21 ET

# INSTRUCTIONS — #235 Font Pairing Tool package

Sent: 2026-12-06 07:19 ET (America/New_York)

## What this is

A deep-test package for https://www.freedailypro.com/tool/font-pairing-tool (Professional). Start at REPORT.md, then PRIORITIES.md, REPRODUCE.md, docs/FIXES.md, and test-cases.md.

## How to retest

1. Guest only. Do not sign in, enter a card, or click ads.
2. `node scripts/px235.mjs` (Playwright + axe-core from /workspace/deep/tools-env).
3. Video: youtube/veh-VoRz4ZU.mp4, contact-sheet.jpg, video-flags.json. Do not quote flagged marketing wording; cite the boolean flags.
4. Font CDN: analysis/font requests are in evidence/px235-results.json (`fontHosts`).

## Layout

- docs/FIXES.md — first line is the Sent timestamp
- evidence/ — screenshots, print PDF, px235-results.json
- src/ — FontPairingTool.tsx, copyText.ts
- youtube/ — mp4, frames, contact sheet, flags
- cites/ — blog text, FAQ, details-flags.json
- scripts/px235.mjs

## Notes for Claude

- No owner name in copy. No “free” / “works offline” in new copy.
- Preview CSS at 0 is a P1 defect (full CSS + font links), not an owner question.
- Typo set is N/A. Do not merge this into Brand Kit.
- Cross-tool (a) is a citation. Item (b) quotes $1 correctly here.
