Sent: 2026-12-06 00:41 ET

# Brief: /tool/merge-pdf residual items (approved Nov 1 2026, all six; most are LIVE)
Page: https://www.freedailypro.com/tool/merge-pdf | Approved Nov 1 2026 (STATUS: "all 6"). Source: `/workspace/web-design/merge-pdf-mobile/merge-pdf-mobile-fix-list.md`.
Live status: **MOSTLY LIVE.** This brief covers only what is still open.

## How to work with us
You are a partner, not a ticket executor. Inspect the real FreeDailyPro code (a Vite/React SPA with Tailwind; the live CSS is `/assets/index-*.css`), restate what you understand, challenge anything weak, and pick the implementation that fits how the existing components are built. Everything below tagged *suggested* is a starting point, not an order. The measured numbers are facts from the live site on **Dec 6 2026 (about 12:30-1:30 AM ET)** in fresh, signed-out headless Chromium (Playwright) at 375x812, 390x844 (mobile, touch) and 1440x900. Nothing here was changed, published or sent from my side.

## Intent
Finish the job on the page that already has the new mobile flow: the last small targets, the 2px header overflow, and making sure the sticky Merge bar truly clears the anchor ad and keeps Feedback reachable. Merge is our best-known PDF tool; the final 10% is polish plus one safety check.

## Why (evidence, Dec 6 live, 3 PDFs / 8 pages loaded)
| Original fix | Status | Measured |
|---|---|---|
| 1 Sticky bar + shrunk dropzone | **LIVE** | bar `[0,748,377,69]` @375, `[0,775,390,69]` @390; "+ Add more files" 48px high (343 wide); "Take photo with camera" hidden once files load; bar shows "3 files . 8 pages" + "Merge 3 PDFs" (48px) |
| 2 File rows | **LIVE (mostly)** | page-range input 112x44, Choose pages 106x44, up/down/remove each 44x44; file name wraps on two lines ("sample-Q3-2026-memo-Morrisville.pdf"); thumbnail beside it |
| 3 Overlaps | **PARTIAL** | back/home stack hidden <640px (live). Feedback sits under the bar (z 40 < 50), so it is unreachable while files are loaded. Anchor-ad clearance **unverified** (bar is `bottom:0`) |
| 4 One buy link | **LIVE** | "Ad-free: $1 day pass . $4.99/month" |
| 5 Result block (full-width 48px Download, "Next steps" row, Clear All away from Download, 44px "Go paid to avoid the mark") | **NOT RE-MEASURED** | needs a real merge (spends a trial use); my Nov 1 audit has the old state. Please verify on staging |
| 6 Tap targets | **PARTIAL** | still <44px: drag handles 32x32 (3x, y775-1153 @390), blank-page checkbox 24x24 (its label row is 60px, fine), "Open from Google Drive" 343x36, "Share this tool" 140x32, related-tool chips (Split PDF, Compress PDF, Rotate PDF) 30px high |
| Shared header overflow | **NOT LIVE** | scrollWidth 377 @375 (390 ok) |
`Clear All` 91x44 and `Arrange all pages` 145x44 are fine.

## Outcomes
1. Remaining controls >=44px: drag handle hit area 44x44 (keep the glyph small), "Open from Google Drive" 44px, related-tool chips and "Share this tool" 44px.
2. Header overflow fixed (no sideways scroll at 375).
3. The Merge bar clears the anchor ad (see spec) and Feedback is reachable above it.
4. The result state is verified or fixed to match fix 5: a full-width 48px primary **Download Merged PDF**, "Continue with Add Page Numbers / Add Watermark" as a smaller secondary row, Clear All away from Download, "Go paid to avoid the mark" a 44px link to /pricing.

### Sticky action bar spec (shared by Crop PDF, PDF Password, HTML to PDF; reuse what Merge/Split already ship)
Live reference (Merge PDF, 3 files loaded): `div.sticky-action-bar.fixed.inset-x-0.z-50.flex.items-center.gap-2.5.border-t.border-border.bg-card.px-4.py-2.5.sm:hidden`, rect `[0,748,377,69]` @375 and `[0,775,390,69]` @390, `bottom:0`, `padding-bottom:10px`, z-index 50, containing a 13px summary ("3 files . 8 pages") and a **48px-high, 134px-wide primary button** ("Merge 3 PDFs"). `main` has `padding-bottom:80px` while it shows. The Feedback button (`z-index:40`, 36x32 at 329,773 @375) sits **underneath** the bar, so Feedback cannot be tapped while a bar is showing.
Build the new bars from that same component so the three tools behave like Merge/Split. Improve it once for all of them:
- `bottom: var(--anchor-h, 0px)` and `padding-bottom: calc(10px + env(safe-area-inset-bottom))`. Set `--anchor-h` with a `ResizeObserver`/`MutationObserver` on the Google anchor element (an `ins.adsbygoogle` with `data-anchor-status="displayed"`, `position:fixed; bottom:0`) when it exists, else 0. **I could not test this: headless never shows the anchor.** Verify on a real phone or with ads enabled.
- Move the Feedback button above the bar while it shows (`bottom: calc(var(--anchor-h,0px) + 69px + 8px)`) so it stays reachable.
- `main` bottom padding = bar height (69) + anchor height + 16px so the last content and the ad slot after the result are never covered.
- Bar is `sm:hidden`; desktop keeps its inline buttons. When the action is not yet possible show the button disabled with the reason in the summary ("Add margins to continue"), not hidden.
- Keep the existing inline button in the DOM for >=640px and screen-reader order; the bar's button must call the same handler (no duplicated logic).
### Shared: header 2px sideways scroll at 375 (affects most pages below)
Measured: `document.documentElement.scrollWidth = 377` at 375 (390 is fine at 390). Culprit: the last header icon button (menu, 44x44, rect left 333 / right 377) inside `div.flex.items-center.gap-1.sm:gap-3` (rect 141-358), inside `div.container.flex.items-center.justify-between.h-16` (content box 17-358, `padding-right:16px`) in `header.sticky.top-0.z-50.glass`. The right group is 236px wide but only 217px is available beside the logo, so it spills 19px past its container and 2px past the viewport.
*Suggested:* under ~380px reduce the group's gap to `gap-0.5` and the container to `px-3` (saves 16+8px), or let the logo wordmark shrink; keep all five icon buttons and keep each tap target 44px (use padding, not a smaller hit area). Do not rely on `overflow-x:hidden` on `html/body` as the only fix. One fix covers every page.

## Acceptance tests (exact repro)
Re-check script: `python3 /workspace/web-design/briefs-2026-12-06/live.py <page-key>` (page keys: pricing, paycheck, mortgage, compound, loan, budget, merge-pdf, crop-pdf, pdf-password, html-to-pdf, tip-calculator, compress-pdf; it needs `executable_path` pointed at an installed Chromium headless shell). It writes `evidence/<page>-<width>-<state>.json` with `sw`, `ih`, `small` (controls under 44px), `fixed` (fixed/sticky elements) and result positions.
1. 375x812 and 390x844: add the three sample PDFs (`samples/`). `small` controls inside `main` (re-check script, state "loaded") must list nothing except text links inside sentences (today: Open from Google Drive 36, drag handles 32, checkbox 24, Share 32, three chips 30).
2. `scrollWidth === innerWidth` at 375 (today 377).
3. `elementFromPoint` at the Feedback button centre returns the Feedback button, and the Feedback rect bottom <= bar top - 8 while the bar shows (today Feedback is covered).
4. With an anchor ad displayed (real device) the bar's bottom equals the anchor top; no overlap.
5. (One trial use, staging) Merge: result Download is 48px, full width, visible without scrolling; counter drops by 1 only on Download.
6. 1440x900 unchanged.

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
Keep every unit. Slots at natural breaks: after the file list, after the result/Download area, before the footer. Never between the bar and the file list. The bar must sit above the anchor.

## DONE / IN PROGRESS / BLOCKED
**DONE (live, verified Dec 6):**
- Sticky Merge bar, shrunk dropzone, 44px row controls, one buy link, hidden back/home.

**IN PROGRESS:**
- Unknown.

**BLOCKED:**
- Anchor-ad clearance can only be verified on a real device/with ads enabled; the merged-result state needs one trial use on staging.

## What Claude must do
1. Close outcomes 1-4 and the shared header fix.
2. Verify the result state on staging (I did not spend a trial use).
3. Check anchor clearance on a real device and tell me the measured value.
