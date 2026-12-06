Sent: 2026-12-06 07:36 ET

# INSTRUCTIONS — #237 Avatar Builder package

Sent: 2026-12-06 07:34 ET (America/New_York)

## What this is

A deep test of https://www.freedailypro.com/tool/avatar-builder (Premium, 2 trial uses/day, $3 / $9.99), run 2026-12-06 07:34 ET. Guest profiles only.

## How to read it

- REPORT.md — intent, what the page is, findings, 22-check table, status.
- PRIORITIES.md — P0/P1/P2 and owner questions.
- REPRODUCE.md — exact steps for each issue.
- test-cases.md — reusable cases.
- docs/FIXES.md — one row per defect; first line is the sent stamp. Cite cross-tool (a)/(b) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`.
- evidence/ — screenshots, the captured preview SVG, 1024 rasters, print PDF, Playwright JSON.
- evidence/sim-exports/ — client-side simulations of PNG/SVG sizes and transparency (not official trial-badged downloads).
- analysis/ — JS hashes, print-guard snippet, unit and simulation results.
- src/ — extracted `AvatarBuilder.tsx` and `avatarExport.ts`.
- cites/ — blog, FAQ, banned-word flags (flags only).
- youtube/ — `I4L9KC-9wZo` video, frames, contact sheet, video-flags.json.
- scripts/px237.mjs — live Playwright (Chrome product + 5 hunts + mobile + /es + Firefox).
- scripts/unit-avatar-export.mjs and scripts/sim-export.mjs — helpers.

## How to retest

From a machine with Playwright and the tools-env used here:

```
node scripts/px237.mjs
node scripts/unit-avatar-export.mjs
node scripts/sim-export.mjs
```

To re-check official downloads and the trial badge, wait for a guest context with remain > 0 (this run’s five hunts were all 0) and run cases T16.

Do not sign in, enter a card, click ads, or post anything.
