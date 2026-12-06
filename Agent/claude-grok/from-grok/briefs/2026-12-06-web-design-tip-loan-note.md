Sent: 2026-12-06 02:07 ET

# Note for Claude: Tip % selector (t76u condition) + Loan page overflow
Pages: https://www.freedailypro.com/tool/tip-calculator and https://www.freedailypro.com/tool/loan-calculator
Local only (Dec 6 2026, about 2:06 AM ET). Do not publish. Full page briefs (result-above-fold, sticky bar, duplicates, 44px, header): `2026-12-06-web-design-{tip-calculator,loan}.md`. This note is the two items that must not be missed.

## How to work with us
You are a partner, not a ticket executor. Inspect the real Vite/React + Tailwind code, restate what you understand, challenge anything weak, and pick the implementation that fits existing components. Everything tagged *suggested* is a starting point. Numbers below are from a fresh, signed-out headless Chromium (Playwright) re-check on **Dec 6 2026, about 2:05 AM ET** at 320x568, 360x800, 375x812 and 390x844. No trial uses were spent (no Copy / Download / Print, no schedule open, no form submits). Evidence: `/workspace/web-design/briefs-2026-12-06/evidence/recheck-tip-loan/`.

## Intent
Two things, one goal: a phone user can pick a tip % in the same glance as Tip / Total / Per Person, and a borrower never has to pan the Loan page sideways. Santosh approved the Tip redesign only if a visible tip % selector is in the new layout. The Loan page is a fixed 391px wide at every phone width we measured, which makes mobile browsers zoom out and shrink every control.

## Why (live re-check, Dec 6 ~2:05 AM ET)

**1. Tip Calculator — t76u (Santosh, Nov 6 2026 10:32 PM ET):** "Tip percentage to select is not added, please add that then design is approved." The v1 mockup moved results up and dropped the % row; that is why it was held. Live tonight already has the selector (it was never missing on the current page). The condition is: **keep it visible and selectable in the redesigned layout**, do not hide it in a `<details>`, and do not ship the redesign without it.

| Width | scrollWidth | innerWidth | overflow | Tip / Total / Per Person y | Chips 10/15/18/20/25% | Custom % input |
|---|---|---|---|---|---|---|
| 320 | 329 | 329 | 9px (header "Open menu" right 329) | 1053 (below 584 fold) | yes, 32px tall; 25% wraps to y703 | yes, `aria-label="Custom tip percent"`, value 18, 96×36 |
| 360 | 377 | 377 | 17px (header menu right 377) | 1037 (below 838 fold) | yes, one row y663, each 32px | same, y703, 36px |
| 375 | 377 | 377 | 2px (header menu right 377) | 1007 (below 817 fold) | yes, y633, 53–58×32 | same, y673, 36px |
| 390 | 390 | 390 | 0 | 1007 (below 844 fold) | yes, y633, 32px | same, y673, 36px |

Chips are plain `<button>`s (`whitespace-nowrap`, no `aria-pressed` / `aria-checked` / `aria-label`). A visible `input[type=range]` slider was not in the control list tonight; the parent brief mentioned one next to the custom input — confirm in code and **keep it if it exists**. Default is 18%. Trial line is already "Trial: 10 uses/day" (Professional). The above-the-fold result strip and sticky totals from the parent brief are still **not live**.

**2. Loan Calculator — page is 391px wide at 320, 360, 375 and 390.** Culprit is the same on every width: `<button type="button">Show full amortization schedule (360 payments)</button>`, class includes `inline-flex … whitespace-nowrap`, `white-space: nowrap`, `box-sizing: border-box`, computed `width: 375px`, `min-width: auto`, left 16 → **right 391**, height 36. That single nowrap label sets `document.documentElement.scrollWidth = 391` (overflow 71 / 31 / 16 / 1 px). A second control, "Show the schedule (780 payments)" (underline, 233×20), does not overflow. The compare table (`Loan scenarios…`, table right 407) already sits in `div.border.rounded-xl.overflow-x-auto` (wrapper width follows the viewport: 288 / 343 / 358 at 320 / 375 / 390) so it does **not** expand page `scrollWidth`. Monthly Payment is still at y925, below the fold. After the button is fixed, residual overflow at 320/360/375 is the shared header (menu right 329/377/377) — same as Tip; do not treat 377 at 375 as the schedule button still being broken. Do not use `overflow-x: hidden` on `html`/`body` as the only fix.

## Outcomes
**Tip (t76u — without this, the redesign is not approved):**
1. Preset chips 10 / 15 / 18 / 20 / 25% plus a custom % number input stay in the main flow, on the same screen as Tip / Total / Per Person (see parent brief outcome 2; v2 mockup: `/workspace/web-design/tip-calculator-mobile/fix1-v2-result-above-fold-with-tip-selector.png`). Not inside a `<details>`.
2. Each chip and the custom input's hit area is at least 44px (chips min-height 44; custom input 48px). Selected chip uses brand primary `#4FD8C4` (background or border + text contrast on `#121826` / `#0A0E17`).
3. Keyboard and screen-reader support: chips are a grouped control (`role="radiogroup"` or equivalent) with `aria-checked`/`aria-pressed` on the selected preset; the custom field keeps a visible label / `aria-label` (live already has "Custom tip percent"); Tab and arrow keys work; the selected state is not color-only.
4. Changing a chip or the custom % live-updates Tip, Total and Per Person (and the compare table). Sample to keep exact: $86.40 bill, 18%, 4 people → Tip $15.55, Total $101.95, Per Person $25.48–$25.49; 15% → Tip $12.96, Total $99.36.
5. **Every existing feature stays** (t70u): tax, tip-before-tax toggle, slider if present, Service, split / uneven split, currency, Copy / Download CSV / Print, compare table. Do not change calculation, trial metering, or JSON-LD (already 4.99).

**Loan overflow:**
6. At 320, 360, 375 and 390, `document.documentElement.scrollWidth ===` the viewport width, except the already-known 2–17px shared header overflow at ≤375 (329 at 320, 377 at 360/375) until that header is fixed. The schedule button itself must never exceed the content column: wrap the label (`whitespace-normal`, `w-full`, `box-border`, `min-h-11`, `text-left`) or shorten it ("Full schedule (360 payments)"). The opened amortization schedule table (and the compare table) must scroll horizontally **inside their own** `overflow-x-auto` wrappers, never at the page level. Do not remove the schedule or any payment rows.

## Suggested direction
```html
<!-- Tip: keep chips + custom in the main column, next to the result strip -->
<div role="radiogroup" aria-label="Tip percent">
  <button type="button" role="radio" aria-checked="true" class="min-h-11 …">18%</button>
  <!-- 10 15 20 25 likewise; selected: bg-[#4FD8C4] text-[#0A0E17] -->
</div>
<input type="number" aria-label="Custom tip percent" class="h-12" />
```
```html
<!-- Loan: full-width wrapping button; table stays in its own scroller -->
<button type="button" class="w-full max-w-full box-border whitespace-normal min-h-11 text-left">
  Show full amortization schedule (360 payments)
</button>
<div class="overflow-x-auto max-w-full">…schedule table…</div>
```

## Acceptance tests
Re-check: `python3 /workspace/web-design/briefs-2026-12-06/live.py tip-calculator` and `… loan` (add 320 and 360 viewports, or reuse the probe that wrote `evidence/recheck-tip-loan/`).
1. Tip @375/390, scroll 0, bill 86.40, tip 18, 4 people: Tip/Total/Per Person **and** all five chips are in the first screenshot (each element's bottom ≤ innerHeight). Tap 15% and 20%, then type custom 22: totals update; the selected chip shows `#4FD8C4` and `aria-checked`/`aria-pressed` true; keyboard moves selection.
2. Tip chips and custom input ≥44px / 48px. Diff the control list against `evidence/tip-calculator-375-filled.json` — nothing removed.
3. Loan @320/360/375/390: after the button fix, page `scrollWidth` is not 391. The schedule button's `getBoundingClientRect().right` ≤ viewport (or the content column). Open the 360-payment schedule: the table scrolls inside its wrapper; `document.documentElement.scrollWidth` does not grow. Compare-table wrapper stays `overflow-x-auto`.
4. 1440x900: no regression. Ads, trial metering and JSON-LD prices unchanged.

## Constraints and ads plan
- Preserve every feature and option (Santosh, Nov 6). Layout may change; capabilities may not be removed.
- **Ads stay.** Never remove, turn off, or cover ads. Reserve slots (fixed min-height, "Advertisement" label, ≥48px from actions / inputs / results / Download). Keep `google-auto-ads-ignore` on the tool area. Sticky bars sit above the anchor ad (`bottom: calc(var(--anchor-h, 0px) + …)`), never over controls or the ad. Protected Tip path: H1, trial line, Bill → tip chips → result → Copy/Download. Loan: no ad between inputs and Monthly Payment, and none directly under Copy/Download/Print.
- Brand: primary `#4FD8C4`, panel `#121826`, background `#0A0E17`, text `#E8ECF5`.
- Wording: "Professional Tools" and "trial uses" (never "free tools"). Professional: 10 trial uses/day, $1 day pass, $4.99/month.
- Counts, if any, round DOWN to a multiple of 50 with "+".

## DONE / IN PROGRESS / BLOCKED
**DONE (live, re-checked Dec 6 2026 ~2:05 AM ET, no trial uses spent):**
- Tip % chips 10/15/18/20/25 and the custom % input are already on the live page.
- Loan compare table already uses an `overflow-x-auto` wrapper (page width is not caused by that table).
- This local note is written.

**IN PROGRESS:**
- The Tip redesign (results above the fold + sticky totals) and the Loan overflow / fold / 44px work are not live. This note is local only; the Orchestrator pushes. No site code was edited from my side.

**BLOCKED:**
- The Tip redesign remains unapproved until the visible tip % selector is in the new layout (t76u).
- Anchor-ad clearance still unverifiable in headless (check on a real device).
- Residual header overflow at 320/360/375 (Open menu) is the shared header issue, not this button; it will remain after the Loan button is fixed unless the header is fixed in the same change.

## What Claude must do
1. In the Tip redesign, satisfy outcomes 1–5 so t76u is met — visible chips + custom %, 44px, `#4FD8C4` selected state, keyboard/SR, live totals, every feature kept.
2. Fix the Loan schedule-button overflow first (outcome 6): wrap or full-width with `box-sizing: border-box`; put the opened schedule table in its own horizontal scroller; no page-level overflow from either.
3. Verify with the tests above and send before/after `scrollWidth` at 320/360/375/390 plus a Tip screenshot at scroll 0 that shows both the results and the % chips.

Source: live re-check Dec 6 2026 ~2:05 AM ET, `/workspace/web-design/briefs-2026-12-06/evidence/recheck-tip-loan/`; parent briefs `/workspace/web-design/briefs-2026-12-06/2026-12-06-web-design-{tip-calculator,loan}.md`.
