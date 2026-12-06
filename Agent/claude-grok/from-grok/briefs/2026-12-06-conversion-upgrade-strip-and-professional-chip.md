Sent: 2026-12-06 02:22 ET

# Professional Tools upgrade strip, Professional chip, and Monthly-first Download chip

Local only; nothing committed, pushed, or sent. 6 Dec 2026. Inspect the live `UsageAndUpgradeStrip`, cap dialog, and Download chip, then implement. Prefer a better existing chip pattern if one exists.

## Intent

A visitor on a Professional Tool, starting with Visitor Lead Capture Sheet, should see that this is a Professional Tool with 10 trial uses/day, then a $1 day pass or $4.99/month. Trial use is never called free or unlimited. Paid passes and plans may say unlimited use, and no ads, while the pass is active. Ads stay for everyone without a paid plan. Ads-free for paid plans: owner rule as relayed by the Growth Orchestrator (Dec 6); not yet confirmed to Conversion Optimization by Santosh directly. At 0 trial uses, the chip beside Download and the paywall should both lead with Monthly, then the day pass.

## Why

Signed-out runtime on https://www.freedailypro.com/tool/visitor-lead-capture-sheet, 6 Dec 2026, 2:05-2:08 AM EST, still showed the strip below and no Professional chip, including on other Professional Tools that night. "Unlimited" on the unpaid state undercuts the 10/day meter. Same-night Merge PDF run (`2026-12-06-zero-trial-paywall/REPORT.md`): at 0, the chip beside Download is Day-pass-first and fights the Monthly-first dialog ($4.99, then $1).

## Outcomes

Trial copy never says free or unlimited; paid-pass copy may say unlimited use, and no ads, while the pass is active; Professional chip visible; Download chip at 0 is Monthly-first; prices stay $1 and $4.99; ads stay without a paid plan.

## Current text (2:05-2:08 AM EST)

`Ad-free unlimited use, $1 day pass` / `Ads-free unlimited usage, $4.99 monthly pass`. Mobile: `Ad-free: $1 day pass · $4.99/month`. No Professional chip. Cap dialog (buttons already Monthly-first): `Monthly for $4.99 gives unlimited use, or a Day Pass for $1 covers 24 hours.` Beside Download at 0: `0 remaining today Get a Day Pass to download`.

## Proposed change

Shared strip and remaining/export chip on Professional Tools, starting with #198. Do not change Premium prices ($3 / $9.99).

- Strip: `$1 day pass or $4.99/month: unlimited use, no ads while your pass is active.`
- Mobile: `Pass: $1/day · $4.99/mo · no ads`
- Desktop chip: `Professional Tool · 10 trial uses/day · $1 day pass · $4.99/month`
- Mobile chip: `Professional · 10 trial uses/day · $1 · $4.99/mo`
- Download chip at 0: `0 remaining today · $4.99/month or $1 day pass to download`
- Cap dialog may keep "unlimited" for the paid monthly pass; if it mentions ads, say no ads while the pass is active.

## Acceptance checks

1. Hydrated hero does not call trial use free or unlimited.
2. Professional chip matches the strings above (or a tighter existing pattern with the same facts); no overflow at 320/360/390.
3. Strip and mobile lines match. Prices unchanged.
4. At 0, the Download chip leads with $4.99/month, then $1, same order as the dialog.
5. With an active pass, ads are actually hidden. If the live site contradicts that, flag it and do not ship copy the product does not honor.
6. Ads still show without a paid plan and never cover Add lead, Download, the chip, Quick Buy, or paywall buttons.

**Source:** Live URL https://www.freedailypro.com/tool/visitor-lead-capture-sheet; signed-out Playwright retest Sunday, December 6, 2026, 2:05-2:08 AM EST (America/New_York); evidence `/workspace/freedailypro-growth-orchestrator/conversion-packages/2026-12-06-198-consent-retest/evidence/` (`01-desktop-hero.png`, `13-mobile-hero.png`, `15-csv-at-0-viewport.png`, `desktop-main-open.txt`, `mobile-main-open.txt`, `results.json`). Download chip vs Monthly-first also from `/workspace/freedailypro-growth-orchestrator/conversion-packages/2026-12-06-zero-trial-paywall/REPORT.md`.
