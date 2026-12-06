Sent: 2026-12-06 00:41 ET

# Brief: /tool/mortgage-calculator mobile fixes (approved Nov 1 2026, all five)
Page: https://www.freedailypro.com/tool/mortgage-calculator | Approved Nov 1 2026. Source: `/workspace/web-design/mortgage-mobile/mortgage-mobile-fix-list.md`.
Live status: **PARTIAL.** Fix 1 (floating back/home) LIVE. Result now sits high on the page (y435 at 375). Fixes 2, 3, 4 (export rows) and 5 are NOT live.

## How to work with us
You are a partner, not a ticket executor. Inspect the real FreeDailyPro code (a Vite/React SPA with Tailwind; the live CSS is `/assets/index-*.css`), restate what you understand, challenge anything weak, and pick the implementation that fits how the existing components are built. Everything below tagged *suggested* is a starting point, not an order. The measured numbers are facts from the live site on **Dec 6 2026 (about 12:30-1:30 AM ET)** in fresh, signed-out headless Chromium (Playwright) at 375x812, 390x844 (mobile, touch) and 1440x900. Nothing here was changed, published or sent from my side.

## Intent
A buyer comparing loans on a phone should read the payment, tap every field and button without error, and meet one clear set of export actions. Calculators are our highest-volume Professional Tools, so small-target and clutter fixes pay back in completed uses and day-pass sales.

## Why (evidence, Dec 6 live)
| Fix | Status | Measured |
|---|---|---|
| 1 Hide floating back/home stack under 640px | **LIVE** | `div.fixed.bottom-6.right-6.max-sm:hidden` computed `display:none` at 375/390; present at 1440 (1376,796 40x88) |
| 2 Tap targets >=44px | **NOT LIVE** | 40 of 49 controls under 44px @375/390: inputs 36px (e.g. `400000` price at y616, `20` down payment y690, `6.5` rate y768, `30` term, start date y842, tax/insurance fields), selects 40px, export buttons 32px, "How this was calculated" summary 20px |
| 3 Header 2px overflow | **NOT LIVE** | scrollWidth 377 @375 (390 ok) |
| 4 One export row + Quick Buy folded | **PARTIAL** | Quick Buy folded **LIVE** (one line "Ad-free: $1 day pass . $4.99/month"). Duplicate export rows **NOT LIVE**: page text contains both "Copy report" (1x) and "Copy result" (1x), "Save as text" (1x), "Print or save as PDF" plus "Print" |
| 5 Notes/disclaimer 12px -> 14px | **NOT LIVE** | 52 text nodes under 13px @390 |
Result position (bonus, keep): "Estimated Monthly Payment" at y435 @375/390, inside the fold. Do not regress it.

## Outcomes
1. All controls under `main` >=44px high at <640px (inputs/selects 48px, checkbox hit area 44px, summary rows 44px).
2. No sideways scroll at 375.
3. One export row only, after the result: Copy report . Download CSV . Print or save as PDF. Remove the second set ("Copy result / Save as text / Print") **only if every capability of the removed set exists in the kept row** (text copy, CSV, print/PDF). If "Save as text" is a distinct capability, keep it inside the single row (a small "More" menu is fine). Preserve every feature.
4. 14px notes and disclaimer; drop the repeated "2026 standard rates" line only if the same fact stays elsewhere on the page.
5. Keep the result inside the first screen.

## Suggested direction
```css
@media (max-width:639px){
 main input[inputmode=decimal], main input[type=date], main select { min-height:48px }
 main a[class*=inline-flex], main button, main summary { min-height:44px }
 input[type=checkbox] { width:24px; height:24px }
 label:has(input[type=checkbox]) { min-height:44px; display:flex; align-items:center }
 main p.text-xs, main .text-xs { font-size:14px; line-height:1.45 }
}
```
Tailwind equivalents: inputs `h-9` -> `h-12 sm:h-9`; selects `h-10` -> `h-12`; export buttons `h-8` -> `h-11`; "Show amortization schedule" summary `py-3`.
### Shared: header 2px sideways scroll at 375 (affects most pages below)
Measured: `document.documentElement.scrollWidth = 377` at 375 (390 is fine at 390). Culprit: the last header icon button (menu, 44x44, rect left 333 / right 377) inside `div.flex.items-center.gap-1.sm:gap-3` (rect 141-358), inside `div.container.flex.items-center.justify-between.h-16` (content box 17-358, `padding-right:16px`) in `header.sticky.top-0.z-50.glass`. The right group is 236px wide but only 217px is available beside the logo, so it spills 19px past its container and 2px past the viewport.
*Suggested:* under ~380px reduce the group's gap to `gap-0.5` and the container to `px-3` (saves 16+8px), or let the logo wordmark shrink; keep all five icon buttons and keep each tap target 44px (use padding, not a smaller hit area). Do not rely on `overflow-x:hidden` on `html/body` as the only fix. One fix covers every page.

## Acceptance tests (exact repro)
Re-check script: `python3 /workspace/web-design/briefs-2026-12-06/live.py <page-key>` (page keys: pricing, paycheck, mortgage, compound, loan, budget, merge-pdf, crop-pdf, pdf-password, html-to-pdf, tip-calculator, compress-pdf; it needs `executable_path` pointed at an installed Chromium headless shell). It writes `evidence/<page>-<width>-<state>.json` with `sw`, `ih`, `small` (controls under 44px), `fixed` (fixed/sticky elements) and result positions.
1. 375x812 and 390x844: `small` array for `main` controls must be empty (today 40/49).
2. `scrollWidth` = viewport width at 375 and 390.
3. `document.body.innerText.match(/Copy (report|result)/g).length` must be 1 (today 2) and Download CSV and print/PDF must still work. Click each on staging and confirm the files/clipboard match the live site.
4. `[...document.querySelectorAll('main *')].filter(e=>e.children.length==0&&e.innerText?.trim().length>5&&parseFloat(getComputedStyle(e).fontSize)<14).length` -> 0 for notes (tiny chart axis text may be exempted, tell me which).
5. "Estimated Monthly Payment" top <= 435 at 375 (no regression).
6. 1440x900 unchanged; FAB present.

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
Keep all units. Reserve fixed-height slots after the result/export row, between the amortization section and About, and before the footer. Never between inputs and the result. Desktop: right sidebar slot allowed in the empty 1440px margin (300x600 sticky) as long as it does not move the tool.

## DONE / IN PROGRESS / BLOCKED
**DONE (live, verified Dec 6):**
- Fix 1 (back/home hidden on phones), Quick Buy folded into one line, result already above the fold, JSON-LD 4.99.

**IN PROGRESS:**
- Unknown.

**BLOCKED:**
- None (anchor ad unverifiable in headless).

## What Claude must do
1. Implement fixes 2, 3, 4 (export row) and 5 with the shared header fix.
2. Verify with the tests above and report before/after numbers.
3. If "Save as text" is not covered by the kept export row, keep it; do not remove a feature.
