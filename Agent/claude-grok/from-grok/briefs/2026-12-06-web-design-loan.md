Sent: 2026-12-06 00:41 ET

# Brief: /tool/loan-calculator mobile fixes (approved Nov 1 2026, all)
Page: https://www.freedailypro.com/tool/loan-calculator | Approved Nov 1 2026 ("all"). Source: `/workspace/web-design/loan-mobile/loan-mobile-fix-list.md`.
Live status: **NOT LIVE** except the Quick Buy fold and the hidden back/home stack. The page still scrolls sideways by 16px.

## How to work with us
You are a partner, not a ticket executor. Inspect the real FreeDailyPro code (a Vite/React SPA with Tailwind; the live CSS is `/assets/index-*.css`), restate what you understand, challenge anything weak, and pick the implementation that fits how the existing components are built. Everything below tagged *suggested* is a starting point, not an order. The measured numbers are facts from the live site on **Dec 6 2026 (about 12:30-1:30 AM ET)** in fresh, signed-out headless Chromium (Playwright) at 375x812, 390x844 (mobile, touch) and 1440x900. Nothing here was changed, published or sent from my side.

## Intent
A borrower should see their monthly payment first, never have to pan sideways, and not wade through three copies of the same export buttons. A phone page wider than the screen also makes mobile browsers zoom out, which shrinks every control: this is the most visible bug in the set.

## Why (evidence, Dec 6 live)
| Fix | Status | Measured |
|---|---|---|
| 1 Result above fold + More options | **NOT LIVE** | "Monthly Payment" label at y925 @375/390 (target y712; folds 817/844). Interest method select (y612), First payment date (y682) and Extra payment (y832) are visible; the only `<details>` are the two "How this was calculated" |
| 1b Quick Buy folded | **LIVE** | one line "Ad-free: $1 day pass . $4.99/month" |
| 2 Sideways scroll | **NOT LIVE** | `scrollWidth = 391` at **both** 375 and 390 (390 should be 390). Culprit: `button` "Show full amortization schedule (360 payments)" 375px wide at left 16 -> right 391 (class `inline-flex ... whitespace-nowrap`). The Feedback button also reaches right 379 at 375 (the layout viewport grows to 391 so `innerHeight` reads 847) |
| 3 Compare table -> cards | **NOT LIVE** | a `<table class="w-full text-sm">` still sits in `div.border.rounded-xl.overflow-x-auto` (left 17, width 390 at y1594) and scrolls inside its wrapper |
| 4 Duplicates | **NOT LIVE** | three export rows: "Copy report . Download CSV . Print or save as PDF" (y2282), "Copy result . Download CSV . Print or save as PDF" (y3451), "Copy result . Save as text . Print" (y3556); two "How this was calculated" (y1251, y3398); workbench tabs (Payment frequency, Solve for, Fees and APR, Deferred and zero-coupon, Compare two loans) are 29px high buttons at y2719-2779, not in a `<details>` |
| 5 Quick Buy copy | **LIVE** | |
| Shared 44px | **NOT LIVE** | 39 of 48 controls under 44px (inputs 36px, selects 40px, export 32px, summary 20px) |

## Outcomes
1. "Monthly Payment" (label + number) inside the first screen at 375x812 and 390x844 with defaults.
2. Interest method, First payment date (+ help text) and Extra monthly payment in a closed `<details>` "More options" (44px summary); opens automatically when any is non-default or `?extra=` is in the URL. All three keep working.
3. **scrollWidth equals the viewport at 375 and 390.** The schedule button wraps (`whitespace-normal`, `w-full`, `min-h-11`, `text-left`) or its label shortens ("Full schedule (360 payments)").
4. Compare-extra-payments table renders as stacked cards under 640px (or drops the repeated "vs No extra payment" sublines), all numbers still present.
5. One export row; one "How this was calculated"; the Loan workbench in a `<details>` ("Loan workbench: payment frequency, solve for, fees/APR, compare two loans"), its second chart/schedule/export visible only when opened. **Do not remove any export capability**: Copy, CSV, Print/PDF and Save as text must all remain reachable (single row with a "More" menu is fine).
6. 44px controls and the shared header fix.

## Suggested direction
```html
<details class="text-sm text-muted-foreground"><summary class="min-h-[44px] flex items-center">More options: interest method, first payment date, extra payment</summary> ... </details>
<button class="w-full whitespace-normal min-h-[44px] text-left">Full schedule (360 payments)</button>
```
```css
@media (max-width:639px){
 .compare-table thead{display:none}
 .compare-table tr{display:grid;grid-template-columns:1fr 1fr 1fr;gap:4px;padding:8px 0}
 .compare-table td:first-child{grid-column:1/-1;font-weight:600}
 main input[inputmode=decimal], main select { min-height:48px } main button, main summary { min-height:44px }
}
```
### Shared: header 2px sideways scroll at 375 (affects most pages below)
Measured: `document.documentElement.scrollWidth = 377` at 375 (390 is fine at 390). Culprit: the last header icon button (menu, 44x44, rect left 333 / right 377) inside `div.flex.items-center.gap-1.sm:gap-3` (rect 141-358), inside `div.container.flex.items-center.justify-between.h-16` (content box 17-358, `padding-right:16px`) in `header.sticky.top-0.z-50.glass`. The right group is 236px wide but only 217px is available beside the logo, so it spills 19px past its container and 2px past the viewport.
*Suggested:* under ~380px reduce the group's gap to `gap-0.5` and the container to `px-3` (saves 16+8px), or let the logo wordmark shrink; keep all five icon buttons and keep each tap target 44px (use padding, not a smaller hit area). Do not rely on `overflow-x:hidden` on `html/body` as the only fix. One fix covers every page.
(On this page the 391px width is the schedule button; the header fix then leaves 375.)

## Acceptance tests (exact repro)
Re-check script: `python3 /workspace/web-design/briefs-2026-12-06/live.py <page-key>` (page keys: pricing, paycheck, mortgage, compound, loan, budget, merge-pdf, crop-pdf, pdf-password, html-to-pdf, tip-calculator, compress-pdf; it needs `executable_path` pointed at an installed Chromium headless shell). It writes `evidence/<page>-<width>-<state>.json` with `sw`, `ih`, `small` (controls under 44px), `fixed` (fixed/sticky elements) and result positions.
1. 375x812 and 390x844: `document.documentElement.scrollWidth === innerWidth` (today 391 and 391) and `innerHeight` is 812/844 (today 847, a sign the layout viewport grew).
2. "Monthly Payment" top + number height <= innerHeight (today y925).
3. Set Extra monthly payment to 100 via the More options: result updates exactly as live does; reload with `?extra=100` (or the existing param) opens the details.
4. `document.body.innerText.match(/Copy (report|result)/g).length === 1`; Download CSV, Print/PDF and Save as text each still function (staging, compare outputs against live).
5. Compare table at 375: no horizontal scroll inside the table wrapper; every figure from the live table is present.
6. `small` controls list empty at 375/390 (today 39/48).
7. 1440x900 unchanged.

## Constraints (owner rules, all apply)
- **Preserve every existing feature and option** (Santosh, Nov 6 2026). You may change layout and where an action sits; you may not remove a capability. Folding something into a `<details>` is fine only if it stays discoverable and keeps working.
- **Ads stay.** Placement only, never removal or turning off (Santosh, Nov 1 2026). Reserve ad space (fixed `min-height`) so nothing shifts; never put an ad over or directly under an action button, input, result or Download (keep >=48px of space and an "Advertisement" label; headless showed the in-content slot margins as `margin: 10px auto 10px 0` and `margin: 24px auto 10px`). See `/workspace/web-design/ads-plan-standard.md`.
- **Sticky bars must sit above the anchor ad** and never cover content, inputs, results or Download: `bottom: calc(var(--anchor-h, 0px))` plus `padding-bottom: calc(10px + env(safe-area-inset-bottom))`, with `main` bottom padding of at least 80px plus the anchor height. The existing live bar (`.sticky-action-bar`, Merge/Split) is `bottom: 0` with `padding-bottom: 10px` and does not account for the anchor yet.
- **Touch targets:** buttons and tappable controls at least 44px high, text inputs 44-48px, bars' primary button 48px.
- **Brand colors:** primary `#4FD8C4`, panel `#121826`, page background `#0A0E17`, text `#E8ECF5`. Error/negative may use `#FF6B6B`.
- **Wording:** say "Professional Tools" and "trial uses" (never "free tools" or "free"). Tiers: Professional Tools 10 trial uses/day, $1 day pass, $4.99/month. Premium Applications 2 trial uses/day, $3 day pass, $9.99/month. Workflow Products have their own plan ($29.99 or $49.99/month), not covered by passes.
- **Counts:** any public count rounds DOWN to a multiple of 50 with "+" (the live whole-site total is 396, so 350+). Do not introduce exact counts.
- Do not change calculation results, trial metering or JSON-LD prices (the live JSON-LD price is already correct for these pages: 4.99 for Professional, 9.99 for Premium).

## Ads plan
Keep every unit. Reserved slots after the result/export row, between the compare section and the workbench, and before About; none between inputs and result or directly under Copy/Download/Print.

## DONE / IN PROGRESS / BLOCKED
**DONE (live, verified Dec 6):**
- Quick Buy copy and fold, back/home hidden on phones, JSON-LD 4.99.

**IN PROGRESS:**
- Unknown.

**BLOCKED:**
- None.

## What Claude must do
1. Fix the schedule-button overflow first (single most visible bug, 16px), then result above the fold, then duplicates and compare cards.
2. Ship the shared header fix once.
3. Verify with the tests above and report before/after numbers.
