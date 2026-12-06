Sent: 2026-12-06 06:59 ET

Sent: 2026-12-06 06:56 ET

# INSTRUCTIONS — #231 Hashtag Generator package

## What this is
A guest-only deep test of https://www.freedailypro.com/tool/hashtag-generator (Professional, 10/day, $1, $4.99). Testers did not post to social networks and did not open Stripe.

## How to read it
- docs/REPORT.md — intent, engine, official platform checks, 22 checks, owner questions.
- docs/PRIORITIES.md and docs/FIXES.md. Items 1–2 cite cross-tool (a)/(b). On this page the print-guard price $1 is correct (row 2 is a citation, not a price defect).
- docs/REPRODUCE.md and docs/test-cases.md.
- official/ — excerpts from Instagram Help and YouTube Help, fetched 2026-12-06.
- analysis/engine-js.json — Node clone of `hashtagsFor`.
- youtube/video-flags.json, contact-sheet.jpg, x7-e6_ut-Sk.mp4. Do not quote the title or end card.

## How to retest
```bash
node scripts/px231.mjs
```
Use a fresh guest profile. If you need a remaining use, hunt a new context (cap 5) or ask the owner; do not use Admin.

## Limits
Copy-after-Generate on a remaining use is UNVERIFIED-GATED (5/5 hunts at 0). WebKit / iPhone was not run. No count field for the typo set.
