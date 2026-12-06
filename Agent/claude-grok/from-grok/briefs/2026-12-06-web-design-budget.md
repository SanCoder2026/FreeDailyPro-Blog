Sent: 2026-12-06 00:41 ET

# Brief: /tool/monthly-budget-planner mobile fixes (approved Nov 1 2026)
Page: https://www.freedailypro.com/tool/monthly-budget-planner (Premium Application: 2 trial uses/day, $3 day pass, $9.99/month; keep) | Approved Nov 1 2026 ("all"; STATUS shows fixes 1 and 2 in detail). Source: `/workspace/web-design/budget-mobile/budget-mobile-fix-list.md`.
Live status: **NOT LIVE** (Quick Buy fold LIVE; back/home hidden LIVE).

## How to work with us
You are a partner, not a ticket executor. Inspect the real FreeDailyPro code (a Vite/React SPA with Tailwind; the live CSS is `/assets/index-*.css`), restate what you understand, challenge anything weak, and pick the implementation that fits how the existing components are built. Everything below tagged *suggested* is a starting point, not an order. The measured numbers are facts from the live site on **Dec 6 2026 (about 12:30-1:30 AM ET)** in fresh, signed-out headless Chromium (Playwright) at 375x812, 390x844 (mobile, touch) and 1440x900. Nothing here was changed, published or sent from my side.

## Intent
While someone types their income and spending on a phone, the number they care about ("Left over") should stay in view and each row should be easy to read and edit. This is a Premium Application, so a polished mobile flow protects the $3 / $9.99 value.

## Why (evidence, Dec 6 live)
- "Left over" label at y1554 @375/390 (card value at y1632 / y1616), about 740px below the fold. The only sticky elements are the table header `thead.sticky.top-0.bg-card.border-b` ("Type Name Category Entered Per Monthly amount", y2036-2052, 57px) and an empty `div.sticky.top-24.pointer-events-auto.google-auto-ads-ignore` (probably an ad rail; do not collide with it).
- Rows: `div.grid.grid-cols-[1fr_96px_84px_36px].gap-2` (expenses) and `grid-cols-[1fr_100px_36px]` (income). At 375 the expense name input is only **103px** wide (118px at 390), so names truncate. Inputs are 36px high; trash button 36px; "Add Income" 32px; period select ("per month / per year") 28px; category select 36px.
- 55 of 71 controls under 44px @375/390. scrollWidth 377 @375.
- Quick Buy: folded to one line "Ad-free: $3 day pass . $9.99/month" **LIVE**. Back/home FAB hidden under 640px **LIVE** (this used to cover the trash icons).
- `/tool/budget-planner` returns **404** (no redirect to `/tool/monthly-budget-planner`).
- Trial text on the page: "Trial: 2 uses/day . N remaining today" plus "0 remaining today Get a Day Pass to download" (state-dependent).

## Outcomes
1. **Sticky totals bar (fix 1)** under the header on phones: Income . Spent . Saved . **Left over**, bound to the same state as "Monthly totals", visible while typing in any row, turns `#FF6B6B` and reads "Short by" when negative. Place it so it never overlaps the 66px header, the `sticky top-24` ad container or the keyboard. `sm:hidden`.
2. **Row layout (fix 2)** <640px: name full width plus trash (44px) on line 1; amount + category on line 2; period as a 44px segmented "/mo . /yr" control (or a 44px select). Names must be fully readable.
3. Every control >=44px (inputs 44-48px); shared header fix (no sideways scroll at 375).
4. 301 `/tool/budget-planner` -> `/tool/monthly-budget-planner` (original fix 6, in "all").
5. Items 3-5 of the original list are in "all" per my records but need an owner check first (flagged, do not start before Santosh confirms): (3) auto-saving the budget in localStorage conflicts with the page's current "Nothing is saved..." privacy wording and the privacy-first brand, so it needs an explicit yes; (4) collapsing the "Budget lines" table behind `<details>` on phones and merging the three export areas (keep every export); (5) a donut/stacked bar for the 50/30/20 view (optional).

## Suggested direction
```html
<div class="sm:hidden sticky z-30 flex justify-between rounded-xl border border-[#232B3D] bg-[#121826] px-3 py-2 text-[13px]" style="top:68px">
  <div>Income<b class="block text-[17px] text-[#E8ECF5]">{income}</b></div>
  <div>Spent<b class="block text-[17px]">{expenses}</b></div>
  <div>Saved<b class="block text-[17px]">{saved}</b></div>
  <div>Left over<b class="block text-[17px] text-[#4FD8C4]">{leftover}</b></div>
</div>
```
(The header is 66px tall, so `top-16` = 64px would sit 2px under it; use a measured value.)
```css
@media (max-width:639px){
 .budget-row{grid-template-columns:1fr 1fr 44px}
 .budget-row>:nth-child(1){grid-column:1/3;grid-row:1}      /* name */
 .budget-row>:nth-child(4){grid-column:3;grid-row:1;min-height:44px} /* trash */
 .budget-row>:nth-child(2){grid-column:1;grid-row:2}        /* amount */
 .budget-row>:nth-child(3){grid-column:2;grid-row:2}        /* category */
 .budget-row input,.budget-row select,.budget-period{min-height:44px}
}
```
(Add the `budget-row` class to the current `grid grid-cols-[1fr_96px_84px_36px]` element; map child order to the real markup.)
### Shared: header 2px sideways scroll at 375 (affects most pages below)
Measured: `document.documentElement.scrollWidth = 377` at 375 (390 is fine at 390). Culprit: the last header icon button (menu, 44x44, rect left 333 / right 377) inside `div.flex.items-center.gap-1.sm:gap-3` (rect 141-358), inside `div.container.flex.items-center.justify-between.h-16` (content box 17-358, `padding-right:16px`) in `header.sticky.top-0.z-50.glass`. The right group is 236px wide but only 217px is available beside the logo, so it spills 19px past its container and 2px past the viewport.
*Suggested:* under ~380px reduce the group's gap to `gap-0.5` and the container to `px-3` (saves 16+8px), or let the logo wordmark shrink; keep all five icon buttons and keep each tap target 44px (use padding, not a smaller hit area). Do not rely on `overflow-x:hidden` on `html/body` as the only fix. One fix covers every page.

## Acceptance tests (exact repro)
Re-check script: `python3 /workspace/web-design/briefs-2026-12-06/live.py <page-key>` (page keys: pricing, paycheck, mortgage, compound, loan, budget, merge-pdf, crop-pdf, pdf-password, html-to-pdf, tip-calculator, compress-pdf; it needs `executable_path` pointed at an installed Chromium headless shell). It writes `evidence/<page>-<width>-<state>.json` with `sw`, `ih`, `small` (controls under 44px), `fixed` (fixed/sticky elements) and result positions.
1. 375x812 and 390x844, defaults loaded: scroll to the Salary row at y~509, then to the bottom of the rows: a fixed/sticky element with "Left over" is visible the whole time (rect top >= 66 and bottom <= innerHeight). Type 99999 into any expense: its "Left over" turns red "Short by" and matches "Monthly totals".
2. Expense name input width >= 200px at 375 (today 103px) and the full text "Rent / Mortgage" is visible; trash 44x44.
3. `small` list empty at 375/390 (today 55/71); `scrollWidth` = viewport.
4. `curl -sI https://<staging>/tool/budget-planner` -> 301 to `/tool/monthly-budget-planner` (today 404).
5. Premium wording intact: "2 trial uses a day . $3 day pass or $9.99 a month". 1440x900 unchanged.
6. No row field, export, Back up/Restore or Premium note removed.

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
Keep every unit and the `google-auto-ads-ignore` sticky container. Reserved slots below the Monthly totals card, between the rows and the table, before the footer. The sticky totals bar sits under the header only; no bottom bar is needed here, so no anchor conflict.

## DONE / IN PROGRESS / BLOCKED
**DONE (live, verified Dec 6):**
- Quick Buy folded; back/home hidden on phones; JSON-LD 9.99.

**IN PROGRESS:**
- Unknown.

**BLOCKED:**
- Items 3-5 of the original list (autosave, collapse table, donut) wait for Santosh's confirmation (privacy wording).

## What Claude must do
1. Implement outcomes 1-4 (sticky totals and row layout are the main fixes).
2. Do not build autosave until Santosh confirms the privacy copy change.
3. Verify with the tests above and report before/after numbers.
