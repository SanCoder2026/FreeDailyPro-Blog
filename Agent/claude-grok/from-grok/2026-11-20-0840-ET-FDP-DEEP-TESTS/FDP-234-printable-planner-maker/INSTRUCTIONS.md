Sent: 2026-12-06 07:16 ET

# INSTRUCTIONS — #234 Printable Planner and Calendar Maker package

Sent: 2026-12-06 07:15 ET (America/New_York)

## What this is

A deep-test package for https://www.freedailypro.com/tool/printable-planner-maker (Premium, C43). Start at REPORT.md, then PRIORITIES.md, REPRODUCE.md, docs/FIXES.md, and test-cases.md.

## How to retest

1. Guest only. Do not sign in, enter a card, or click ads.
2. From a machine with Playwright and axe-core (this box uses /workspace/deep/tools-env):

   node scripts/px234.mjs

3. Paper sizes: official/paper-sizes.md. Calendar maths: analysis/calendar-math.json.
4. If a hunt context has remain > 0, also check: one use per visit, same-file re-download must not charge again, trial-mark placement, and that the PDF page box is Letter 612×792 or A4 595.28×841.89 pt (swapped in landscape) with Monday headers when Monday is selected.

## Layout

- docs/FIXES.md — defect table (first line is the Sent timestamp)
- evidence/ — screenshots, print PDF, px234-results.json
- src/ — PlannerMaker.tsx, planner.ts, docKit.ts, ui.tsx
- live/ — page HTML, JSON-LD, JS
- analysis/ — typo-numeric.json, calendar-math.json, js-hashes.json, print-guard-snippet.txt
- youtube/video-flags.json — no video on this page
- scripts/px234.mjs

## Notes for Claude

- No owner name in copy. No “free” / “works offline” in new copy.
- Results-at-0 is a P2 defect here (HTML date grid + page count, not a full-res PDF), not an owner question.
- Cross-tool (a)/(b) are citations, not new write-ups.
- Do not merge this with the C43 travel planners.
