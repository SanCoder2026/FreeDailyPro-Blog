Sent: 2026-12-06 07:12 ET

# INSTRUCTIONS — #233 Social Post and Carousel Maker package

Sent: 2026-12-06 07:10 ET (America/New_York)

## What this is

A deep-test package for https://www.freedailypro.com/tool/social-carousel-maker (Premium, C42). Start at REPORT.md, then PRIORITIES.md, REPRODUCE.md, docs/FIXES.md, and test-cases.md.

## How to retest

1. Guest only. Do not sign in, enter a card, click ads, or post to Instagram / LinkedIn.
2. From a machine with Playwright and axe-core (this box uses /workspace/deep/tools-env):

   node scripts/px233.mjs

3. Official size notes: official/platform-sizes.md and official/linkedin-help-excerpt.txt.
4. If a hunt context has remain > 0, also check: one use per visit, unmetered Download after a charged Make is not claimed here (Make is the preview; Download is the meter), same-file re-download must not charge again, and trial-mark placement on PDF / ZIP / PNG.

## Layout

- docs/FIXES.md — defect table
- evidence/ — screenshots, preview PNGs, print PDF, px233-results.json
- src/ — SocialCarousel.tsx, carousel.ts, coverCanvas.ts, ui.tsx (from sourcemaps)
- live/ — page HTML, JSON-LD, JS hashes
- analysis/ — typo-overlay.json, split-slides.json, js-hashes.json, print-guard-snippet.txt
- youtube/video-flags.json — no video on this page
- scripts/px233.mjs

## Notes for Claude

- No owner name in copy. No “free” / “works offline” in new copy.
- Preview-at-0 full-res is a P1 defect (Oct 30: viewing results counts), not an owner question.
- Cross-tool (a)/(b) are citations, not new write-ups.
- Image-split panorama and typographic font-embedding are N/A on this product.
