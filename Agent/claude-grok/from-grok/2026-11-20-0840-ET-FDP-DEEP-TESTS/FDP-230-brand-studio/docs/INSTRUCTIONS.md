Sent: 2026-12-06 06:48 ET

Sent: 2026-12-06 06:45 ET

# INSTRUCTIONS — #230 Brand Studio package

## What this is
A guest-only deep test of https://www.freedailypro.com/tool/brand-studio (Workflow Product, live $29.99/month, 7-day trial the first time). The desk is behind sign-in. Testers stopped at `/profile`. Nothing was typed. Stripe was not opened.

## How to read it
- docs/REPORT.md — intent, live tier, C37 ladder, 22 checks, owner questions.
- docs/PRIORITIES.md — P0/P1/P2.
- docs/FIXES.md — one row per defect. Items 1–2 cite cross-tool (a)/(b) in `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`; on this page the expected print-guard price is $29.99/month, never $1 or $3.
- docs/REPRODUCE.md and docs/test-cases.md.
- evidence/ — screenshots, print PDF, px230-results.json.
- src/ — extracted TypeScript (BrandStudio, gate, desk file, pack helpers, workflowPlans).
- live/ — HTML, JS, JSON-LD.
- cites/details-flags.json — banned-word flags (do not quote hits).
- youtube/video-flags.json — no video on the live page.
- /workspace/deep/site-map/SIGNIN-NEEDED.md — the sign-in URL and what sits behind it.

## How to retest
```bash
node scripts/px230.mjs
```
Use a fresh guest profile. If you must see the desk, open the live page on the box computer and ask the owner to sign in; do not enter credentials yourself, and do not complete Stripe.

## Limits of this package
Official Brand Pack files, BrandBar handoff, live typo/XSS, trial marks, and Stripe amounts are UNVERIFIED-GATED. WebKit / iPhone was not run. There is no video to frame-review.
