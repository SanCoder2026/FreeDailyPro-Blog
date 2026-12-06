Sent: 2026-12-06 00:41 ET

# Brief: /tool/compound-interest mobile fixes (approved Nov 1 2026, all seven)
Page: https://www.freedailypro.com/tool/compound-interest | Approved Nov 1 2026 (STATUS: "All 7 approved"). Source: `/workspace/web-design/compound-mobile/compound-mobile-fix-list.md`.
Live status: **PARTIAL.** Fix 2 (back/home hidden on phones) and the Quick Buy fold are LIVE. Fixes 1 (result above the fold + More options), 3 (44px), 4 (overflow), 5 (301 redirect) and 6 (14px text) are NOT live. Fix 7 (chart, optional) not built.

## How to work with us
You are a partner, not a ticket executor. Inspect the real FreeDailyPro code (a Vite/React SPA with Tailwind; the live CSS is `/assets/index-*.css`), restate what you understand, challenge anything weak, and pick the implementation that fits how the existing components are built. Everything below tagged *suggested* is a starting point, not an order. The measured numbers are facts from the live site on **Dec 6 2026 (about 12:30-1:30 AM ET)** in fresh, signed-out headless Chromium (Playwright) at 375x812, 390x844 (mobile, touch) and 1440x900. Nothing here was changed, published or sent from my side.

## Intent
Someone projecting savings should see "Final Balance" right away and be able to change years, rate and deposits without hunting. Compound interest is a high-intent calculator; the answer above the fold plus clean tap targets lifts completed uses, and a working old URL stops losing search traffic to a 404.

## Why (evidence, Dec 6 live)
| Fix | Status | Measured |
|---|---|---|
| 1 Result above the fold | **NOT LIVE** | "Final Balance" label at y920 @375 and @390 (folds 817/844). Nov 1 mockup target y747. Inflation, "Contributions made" (At the end of each period...) and "Start date (optional)" are all still visible fields (y682-y762); the only `<details>` on the page is "Details" at y1071 |
| 1b Quick Buy folded into the trial line | **LIVE** | one line "Ad-free: $1 day pass . $4.99/month" on mobile; two Quick Buy rows remain at >=1440 (fine) |
| 2 Hide back/home stack <640px | **LIVE** | `display:none` at 375/390, present at 1440 |
| 3 Tap targets | **NOT LIVE** | 22 of 30 controls under 44px: inputs 36px (`1000` y450, `0` y530, `7`, `10` y606), selects 40px, "Show year-by-year table" 34px, "Details" 16px, Copy result 32px |
| 4 Header overflow | **NOT LIVE** | scrollWidth 377 @375 |
| 5 301 redirect `/tool/compound-interest-calculator` | **NOT LIVE** | `curl -I` returns **404** (no redirect, no Location) |
| 6 12px notes/table -> 14px | **NOT LIVE** | 24 text nodes under 13px @390 |
| 7 Contributed-vs-interest chart | not built (optional, M) | |
The trial line text is intermittently "0 remaining today" on this box (shared IP); ignore it.

## Outcomes
1. At 375x812 and 390x844 the "Final Balance" card (label and number) is fully inside the fold with the default inputs.
2. Years + compounding frequency share one row; Inflation, "Contributions made" (timing) and Start date (+ help text) sit in a closed-by-default `<details>` "More options (inflation, timing, start date)" with a 44px summary; it opens automatically when any of them differs from default or comes from the URL. Nothing is removed, every option still works.
3. Every control >=44px (inputs/selects 48px); `Details` and the table toggle are 44px rows.
4. No sideways scroll at 375.
5. `GET /tool/compound-interest-calculator` (and the locale-prefixed forms, e.g. `/de/...`) answers `301 -> /tool/compound-interest`. Keep the 404 page free of hreflang.
6. Notes and table text 14px.
7. (Optional) A small stacked bar (contributed vs interest) above the year table; skip if it pushes the result below the fold.

## Suggested direction
```html
<p>Trial: 10 uses/day . N remaining today . <a href="/pricing">Go ads-free from $1</a></p>
<details class="col-span-2"><summary class="min-h-[44px] flex items-center text-sm">More options (inflation, timing, start date)</summary> ... </details>
```
```css
@media (max-width:639px){ main input[inputmode=decimal], main input[type=date], main select { min-height:48px }
 main a[class*=inline-flex], main button, main summary { min-height:44px }
 main p.text-xs, main table { font-size:14px } }
```
Redirect (framework-specific, adjust to how the SPA/host handles redirects): `{ source:'/:lang(de|es|fr|hi|id|ja|ko|pt|zh)?/tool/compound-interest-calculator', destination:'/:lang/tool/compound-interest', permanent:true }`.
### Shared: header 2px sideways scroll at 375 (affects most pages below)
Measured: `document.documentElement.scrollWidth = 377` at 375 (390 is fine at 390). Culprit: the last header icon button (menu, 44x44, rect left 333 / right 377) inside `div.flex.items-center.gap-1.sm:gap-3` (rect 141-358), inside `div.container.flex.items-center.justify-between.h-16` (content box 17-358, `padding-right:16px`) in `header.sticky.top-0.z-50.glass`. The right group is 236px wide but only 217px is available beside the logo, so it spills 19px past its container and 2px past the viewport.
*Suggested:* under ~380px reduce the group's gap to `gap-0.5` and the container to `px-3` (saves 16+8px), or let the logo wordmark shrink; keep all five icon buttons and keep each tap target 44px (use padding, not a smaller hit area). Do not rely on `overflow-x:hidden` on `html/body` as the only fix. One fix covers every page.

## Acceptance tests (exact repro)
Re-check script: `python3 /workspace/web-design/briefs-2026-12-06/live.py <page-key>` (page keys: pricing, paycheck, mortgage, compound, loan, budget, merge-pdf, crop-pdf, pdf-password, html-to-pdf, tip-calculator, compress-pdf; it needs `executable_path` pointed at an installed Chromium headless shell). It writes `evidence/<page>-<width>-<state>.json` with `sw`, `ih`, `small` (controls under 44px), `fixed` (fixed/sticky elements) and result positions.
1. 375x812 / 390x844: `document.evaluate` or `find` the leaf element with text "Final Balance"; its top + the number's height <= innerHeight (today top y920).
2. Change Inflation to 3 -> the More options `<details>` is open after reload with `?inflation=3` (or whatever param the page already uses); with defaults it is closed. Final balance values unchanged vs live for the same inputs (example: defaults).
3. `small` controls list empty at 375/390; `scrollWidth` = viewport.
4. `curl -sI https://<staging>/tool/compound-interest-calculator` -> `301` and `location: .../tool/compound-interest` (today 404). Also `/budget-planner`-style old URLs are covered under the Budget brief.
5. 1440x900 unchanged (Quick Buy rows may remain; FAB present).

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
Keep every unit. Put each "Discover more" row in a fixed `min-height` slot at a natural break: after the result/export block, between the year table and About, before the footer. Auto-ads stay excluded from the tool area (`google-auto-ads-ignore`). Nothing between inputs and the result.

## DONE / IN PROGRESS / BLOCKED
**DONE (live, verified Dec 6):**
- Back/home hidden on phones; Quick Buy folded; JSON-LD 4.99.

**IN PROGRESS:**
- Unknown.

**BLOCKED:**
- Redirect needs wherever redirects are configured (server/host), which I cannot see.

## What Claude must do
1. Implement outcomes 1-6 (result above the fold + redirect are the priorities).
2. Reuse the shared header fix.
3. Verify and report numbers; confirm the redirect with the curl test.
