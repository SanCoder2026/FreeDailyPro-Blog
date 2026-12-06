Sent: 2026-12-06 07:04 ET

Sent: 2026-12-06 07:02 ET

# INSTRUCTIONS — #232 Social Media Asset Formatter package

## What this is
A guest-only deep test of https://www.freedailypro.com/tool/social-media-formatter. The live product is an **image** batch resizer (14 platform crops), not a Unicode text formatter. Testers did not post to social networks and did not open Stripe.

## How to read it
- docs/REPORT.md — scope note, official size check, 22 checks, owner questions.
- docs/FIXES.md — items 1–2 cite cross-tool (a)/(b). On this page the print-guard price $1 is correct (row 2 is a citation, not a price defect).
- official/platform-sizes.md — Help URLs fetched 2026-12-06.
- youtube/video-flags.json and contact-sheet.jpg. Do not quote the title, title card, or end card.

## How to retest
```bash
node scripts/px232.mjs
```
Uses `corpus/test-1600x1200.png`. Fresh guest profile. If you need a remaining use, hunt a new context (cap 5) or ask the owner; do not use Admin.

## Limits
Official downloaded PNG/ZIP pixel checks and same-visit re-download are UNVERIFIED-GATED (5/5 hunts at 0). WebKit / iPhone was not run. Text-formatter cases are N/A here.
