Sent: 2026-12-06 00:41 ET

# Brief: /tool/paycheck-calculator mobile fixes (approved Nov 1 2026, all six)
Page: https://www.freedailypro.com/tool/paycheck-calculator | Approved by Santosh Nov 1 2026 (all fixes, plus the monthly plan beside the day pass). Source: `/workspace/web-design/paycheck-mobile/paycheck-mobile-fix-list.md`.
Live status: **PARTIAL.** Quick Buy rows are folded into one trial line (live); the result is still below the first screen, controls are still under 44px, header overflow remains.

## How to work with us
You are a partner, not a ticket executor. Inspect the real FreeDailyPro code (a Vite/React SPA with Tailwind; the live CSS is `/assets/index-*.css`), restate what you understand, challenge anything weak, and pick the implementation that fits how the existing components are built. Everything below tagged *suggested* is a starting point, not an order. The measured numbers are facts from the live site on **Dec 6 2026 (about 12:30-1:30 AM ET)** in fresh, signed-out headless Chromium (Playwright) at 375x812, 390x844 (mobile, touch) and 1440x900. Nothing here was changed, published or sent from my side.

## Intent
Someone typing a salary should see their take-home pay without scrolling, tap fields comfortably, and not be thrown off by clutter. This is a Professional Tool and an entry point to the $1 day pass / $4.99 plan, so the answer must be visible the moment they enter a number.

## Why (evidence, Dec 6 live)
| Item | 375x812 | 390x844 | Approved target |
|---|---|---|---|
| Result label "Estimated Take-Home Pay (bi-weekly)" top | y863 (fold 817) | y863 (fold 844) | whole result card inside the fold (Nov 1 mockup moved it to y759) |
| Quick Buy rows | folded: one line "Ad-free: $1 day pass . $4.99/month" **LIVE** | same **LIVE** | one line |
| 401(k) %, Health premium / check, HSA/FSA / year | still one 3-column row at y674, always visible | same | inside a closed `<details>` |
| Controls under 44px | 23 of 31 (Salary/Hourly tabs 29px, inputs 36px, selects 40px) | 23 of 31 | all >=44px (inputs 48px) |
| scrollWidth | 377 (2px sideways) | 390 | = viewport |
| Text under 13px | 24 text nodes | n/a | >=14px for notes and disclaimer |
| "Share this tool" blocks | 1 (bottom) plus the H1 share icon | same | keep the H1 share, drop the duplicate block |
1440x900: unaffected (no fixed bar, back/home FAB at 1376,796 is correct on desktop). JSON-LD price 4.99 (correct). Trial line text: "Trial: 10 uses/day . N remaining today".

## Outcomes
1. At 375x812 and 390x844 the take-home number and its label are fully inside the first screen with the default sample salary (75000, bi-weekly) and the trial line / ad-free line visible above it.
2. Pre-tax deductions (401(k) %, Health premium / check, HSA/FSA / year) live in a closed-by-default `<details>` ("+ Pre-tax deductions (401k, health, HSA)", summary >=44px) that opens automatically when any value is non-zero or comes from the URL.
3. All inputs, selects, tabs and result actions >=44px (inputs 48px) at <640px.
4. No sideways scroll at 375 (shared header fix).
5. Disclaimer 14px with a one-line summary and a "What's included" `<details>`.
6. Keep both "Discover more" ad units in reserved slots; remove only the duplicate lower "Share this tool" block.
7. Optional: a sticky mini result bar "Take-home $X / check" once the result card scrolls out of view (must clear the anchor ad).

## Suggested direction (interpret freely)
```css
@media (max-width:640px){
  input[inputmode=decimal], select { height:48px; }      /* Input h-9 -> h-12 sm:h-9 */
  [role=tab] { min-height:44px; }                         /* TabsTrigger: Salary / Hourly 29px today */
  .result-actions a, .result-actions button { min-height:44px; }
  .related-tools a { min-height:44px; display:flex; align-items:center; }
}
```
Deductions grid: `grid-cols-3` -> `grid-cols-1 sm:grid-cols-3` (or two columns with HSA spanning); shorten the label "Health premium / check" to "Health / check". Disclaimer `text-xs` -> `text-sm`.
### Shared: header 2px sideways scroll at 375 (affects most pages below)
Measured: `document.documentElement.scrollWidth = 377` at 375 (390 is fine at 390). Culprit: the last header icon button (menu, 44x44, rect left 333 / right 377) inside `div.flex.items-center.gap-1.sm:gap-3` (rect 141-358), inside `div.container.flex.items-center.justify-between.h-16` (content box 17-358, `padding-right:16px`) in `header.sticky.top-0.z-50.glass`. The right group is 236px wide but only 217px is available beside the logo, so it spills 19px past its container and 2px past the viewport.
*Suggested:* under ~380px reduce the group's gap to `gap-0.5` and the container to `px-3` (saves 16+8px), or let the logo wordmark shrink; keep all five icon buttons and keep each tap target 44px (use padding, not a smaller hit area). Do not rely on `overflow-x:hidden` on `html/body` as the only fix. One fix covers every page.

## Acceptance tests (exact repro)
Re-check script: `python3 /workspace/web-design/briefs-2026-12-06/live.py <page-key>` (page keys: pricing, paycheck, mortgage, compound, loan, budget, merge-pdf, crop-pdf, pdf-password, html-to-pdf, tip-calculator, compress-pdf; it needs `executable_path` pointed at an installed Chromium headless shell). It writes `evidence/<page>-<width>-<state>.json` with `sw`, `ih`, `small` (controls under 44px), `fixed` (fixed/sticky elements) and result positions.
1. 375x812: load `/tool/paycheck-calculator`, wait 3s. `[...document.querySelectorAll('main *')].find(e=>/Estimated Take-Home Pay/.test(e.textContent)&&e.children.length<=1).getBoundingClientRect().bottom` plus the number's height must be <= 812; same at 390x844 (<= 844). Today the label top alone is y863.
2. Set 401(k) % to 5, reload nothing: the `<details>` opens automatically; with all three at 0 it is closed. Result values with deductions unchanged from today (same inputs, same numbers; compare against the live site).
3. `small` list from the re-check script must be empty for tabs, inputs, selects and result buttons at 375 and 390.
4. `document.documentElement.scrollWidth` = 375 at 375, 390 at 390.
5. 1440x900 layout and the desktop back/home FAB (`div.fixed.bottom-6.right-6.max-sm:hidden`) unchanged.
6. Wording: "Professional Tools", "trial uses"; no "free tools".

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
Keep every unit. Keep both "Discover more" rows but give each a fixed `min-height` slot at a section break (after the result/export area, before the footer); a new slot is allowed below the result card. Never between the inputs and the result. A sticky mini result bar, if built, sits above the anchor ad.

## DONE / IN PROGRESS / BLOCKED
**DONE (live, verified Dec 6):**
- Quick Buy rows folded into one ad-free line; monthly plan shown beside the day pass.
- JSON-LD price corrected to 4.99.
- Back/home floating buttons hidden under 640px.

**IN PROGRESS:**
- Unknown whether Claude has a branch for outcomes 1-6.

**BLOCKED:**
- Anchor-ad clearance for the optional sticky mini bar is unverifiable in headless.

## What Claude must do
1. Implement outcomes 1-6 (result above the fold is the money fix).
2. Reuse the shared header fix.
3. Verify with the tests above and report before/after numbers (take-home label y, small count, scrollWidth).
