Sent: 2026-12-06 00:41 ET

# Brief: /tool/tip-calculator result above the fold + sticky totals (conditionally approved Nov 6 2026, t76u)
Page: https://www.freedailypro.com/tool/tip-calculator | Santosh, Nov 6 2026 10:32 PM ET (t76u): "Tip percentage to select is not added, please add that then design is approved". Condition: the tip % selector must be visible and selectable in the new layout. The v2 mockup with the selector is `/workspace/web-design/tip-calculator-mobile/fix1-v2-result-above-fold-with-tip-selector.png`. Hand-off (never sent): `tip-calculator-mobile-claude-handoff.md`; fix list `tip-calculator-mobile-fix-list.md`.
Live status: **NOT LIVE.** (Held locally and unsent until now; this brief is the first delivery.)

## How to work with us
You are a partner, not a ticket executor. Inspect the real FreeDailyPro code (a Vite/React SPA with Tailwind; the live CSS is `/assets/index-*.css`), restate what you understand, challenge anything weak, and pick the implementation that fits how the existing components are built. Everything below tagged *suggested* is a starting point, not an order. The measured numbers are facts from the live site on **Dec 6 2026 (about 12:30-1:30 AM ET)** in fresh, signed-out headless Chromium (Playwright) at 375x812, 390x844 (mobile, touch) and 1440x900. Nothing here was changed, published or sent from my side.

## Intent
Someone splitting a bill on a phone should see Tip, Total and Per Person immediately while still picking the tip % right there, with no scrolling back and forth. The first design moved the results up but dropped the tip % row out of view and Santosh rejected that; the condition is the point of this brief.

## Why (evidence, Dec 6 live, bill 86.40 typed, defaults 18%, 1 person)
- Result labels "Tip", "Total", "Per Person" at **y1007 @375 and @390**, below the 817/844 fold by ~190px/163px. Bill Amount at y433 (input 36px, 256 wide), Tax y507, "Tip on the amount before tax" toggle y567 (32x18), tip % chips 10/15/18/20/25 at y633 (each 32px high, 53-58 wide), custom % input y673 (36px) and slider, Service select y751 (40px), Split between y853 (36px), second toggle y923 (32x18), Copy result / Download CSV / Print at y1685-1725 (32px).
- Sticky elements: only the compare table header `thead.sticky.top-0.bg-card.border-b` ("Tip % Tip Total You pay", y1121, 37px). No totals bar exists.
- 31 of 40 controls under 44px @375/390.
- Correct today: "Trial: 10 uses/day . N remaining today", "Ad-free: $1 day pass . $4.99/month" (Professional tier), JSON-LD price 4.99 (the old "0" bug is fixed). Typing the bill spends nothing (Nov 6 audit: counter stayed at 10; today's box counter already read 0, so I could not re-prove it). 1440x900 shows the same `thead` sticky only.
- Sample result (keep exact): $86.40 bill, 18%, 4 people -> Tip $15.55, Total $101.95, Per Person $25.48-$25.49.

## Outcomes
1. Tip / Total / Per Person sit directly under the trial/ad-free lines, above Bill Amount, fully inside the fold at 375x812 and 390x844 (the v2 mockup puts the result strip right under the ad-free link).
2. **The tip % selector stays visible and selectable in the main flow**: the 10/15/18/20/25% chips, the custom % input and the slider remain on the same screen as the result (v2 mockup shows chips right under Bill/Tax/toggle; target: result strip + Bill + Tax + chips all in one 812px screen, or result + chips if Bill needs to scroll). Do not hide the chips in a `<details>`.
3. Keep **every** feature and option visible/usable (t70u): tax, tip-before-tax toggle, round up, service (the v2 mockup folds Service into "Service tips (optional)"; the owner-facing scope did not authorize folding, so keep Service visible or leave it exactly where it is relative to the chips; only reorder), split/uneven split, currency, Copy/Download CSV/Print, compare table.
4. A sticky mini totals bar ("Tip $15.55 . Total $101.95 . Each $25.48") appears once the result card has scrolled out of view, above the anchor ad, so totals stay visible while editing Split / uneven items lower on the page.
5. Chips and buttons >=44px, inputs 48px, toggles' hit area 44x44 (keep the switch art small). Compare-table caption must not truncate.
6. Calculation unchanged; no schema/metering change.

## Suggested direction
```css
.tip-sticky-totals{ position:fixed; left:8px; right:8px; bottom:calc(var(--anchor-h,0px) + 8px + env(safe-area-inset-bottom)); z-index:40 }
main{ padding-bottom:calc(var(--anchor-h,0px) + 76px) }
@media (max-width:640px){
  #tip-bill, input[aria-label="Tax amount"], input[aria-label="Custom tip percent"], input[aria-label="Number of people"]{ min-height:48px; height:48px }
  main button{ min-height:44px }                      /* includes the 10/15/18/20/25% chips */
  .result-actions a, .result-actions button{ min-height:44px }
}
```
(Selector names come from my Nov 6 audit; confirm them in the code.) Show the sticky bar with an `IntersectionObserver` on the result card. Keep the Feedback button reachable (move it above the bar while visible).
### Shared: header 2px sideways scroll at 375 (affects most pages below)
Measured: `document.documentElement.scrollWidth = 377` at 375 (390 is fine at 390). Culprit: the last header icon button (menu, 44x44, rect left 333 / right 377) inside `div.flex.items-center.gap-1.sm:gap-3` (rect 141-358), inside `div.container.flex.items-center.justify-between.h-16` (content box 17-358, `padding-right:16px`) in `header.sticky.top-0.z-50.glass`. The right group is 236px wide but only 217px is available beside the logo, so it spills 19px past its container and 2px past the viewport.
*Suggested:* under ~380px reduce the group's gap to `gap-0.5` and the container to `px-3` (saves 16+8px), or let the logo wordmark shrink; keep all five icon buttons and keep each tap target 44px (use padding, not a smaller hit area). Do not rely on `overflow-x:hidden` on `html/body` as the only fix. One fix covers every page.

## Acceptance tests (exact repro)
Re-check script: `python3 /workspace/web-design/briefs-2026-12-06/live.py <page-key>` (page keys: pricing, paycheck, mortgage, compound, loan, budget, merge-pdf, crop-pdf, pdf-password, html-to-pdf, tip-calculator, compress-pdf; it needs `executable_path` pointed at an installed Chromium headless shell). It writes `evidence/<page>-<width>-<state>.json` with `sw`, `ih`, `small` (controls under 44px), `fixed` (fixed/sticky elements) and result positions.
1. 375x812 and 390x844: load, type 86.40 in Bill Amount, set tip 18 and people 4. In one screenshot at scroll 0 the Tip/Total/Per Person values AND the five tip % chips are visible (every element's bottom <= innerHeight). Today the result is at y1007.
2. Tap 15%, 20% and type a custom 22: results update ($86.40 at 15% -> Tip $12.96, Total $99.36) and the selected chip highlights; the slider still moves it.
3. Scroll to Split between: the sticky totals bar is visible and matches the main result; scroll back up: it disappears; it never covers the Split input, Copy/Download/Print or the anchor ad (anchor clearance unverifiable in headless: check on a device).
4. `small` controls list empty at 375/390 (today 31/40).
5. `scrollWidth === innerWidth` at 375 and 390 (today 377 at 375).
6. All features in outcome 3 still present: diff the control list in `evidence/tip-calculator-375-filled.json`.
7. 1440x900: layout unchanged or improved, no mobile bar. Copy still spends a trial use as today (do not change metering).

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
Keep every unit; the tool area keeps `google-auto-ads-ignore`. Protected path: H1, trial line, Bill -> tip chips -> result -> Copy/Download. Reserved slots: below the result card, after Copy/Download, between About and FAQ, before the footer; desktop right rail optional. The sticky bar goes above the anchor.

## DONE / IN PROGRESS / BLOCKED
**DONE (live, verified Dec 6):**
- Trial line, ad-free line and JSON-LD price 4.99 are correct and live.

**IN PROGRESS:**
- The earlier hand-off was never sent; this is the first delivery.

**BLOCKED:**
- Anchor-ad clearance unverifiable in headless.

## What Claude must do
1. Implement outcomes 1-5, honoring the tip-% condition and not folding Service.
2. Verify with the tests above, including the exact sample, and send measured numbers.
3. Send me the staging link so I can re-check at 375/390 before Santosh sees it.
