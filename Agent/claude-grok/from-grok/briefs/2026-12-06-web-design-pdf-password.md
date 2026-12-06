Sent: 2026-12-06 00:41 ET

# Brief: /tool/pdf-password sticky Protect + Download (approved Nov 6 2026, t72u)
Page: https://www.freedailypro.com/tool/pdf-password | Approved by Santosh Nov 6 2026 (t72u): sticky Protect + sticky Download only, keep every feature (t70u). Hand-off: `/workspace/web-design/pdf-password-mobile/pdf-password-mobile-claude-handoff.md`, fix list `pdf-password-mobile-fix-list.md`. PR #1 holds the written brief only.
Live status: **NOT LIVE.**

## How to work with us
You are a partner, not a ticket executor. Inspect the real FreeDailyPro code (a Vite/React SPA with Tailwind; the live CSS is `/assets/index-*.css`), restate what you understand, challenge anything weak, and pick the implementation that fits how the existing components are built. Everything below tagged *suggested* is a starting point, not an order. The measured numbers are facts from the live site on **Dec 6 2026 (about 12:30-1:30 AM ET)** in fresh, signed-out headless Chromium (Playwright) at 375x812, 390x844 (mobile, touch) and 1440x900. Nothing here was changed, published or sent from my side.

## Intent
Protecting a PDF is a three-step job (add file, set a password, press Protect, download). On a phone the Protect button should be one thumb-tap away the moment both passwords match, and Download should be just as obvious afterwards. This is a Professional Tool people pay $1 for when they need it done now.

## Why (evidence, Dec 6 live, sample `samples/sample-Q3-2026-memo-Morrisville.pdf`, password "Test-1234!" typed twice)
- Ready state: **Protect PDF 111x36 at y922 @375 and @390** (about 110px below the 812 fold, 78px below the 844 fold) behind three permission checkboxes (24x24) and a warning card. Reset 70x36 beside it.
- No fixed/sticky element exists except Feedback (36x32 at 329,773 / 342,800).
- Other sizes @375: One file / Several files 76x32 and 109x32 (y372), password inputs 343x36 (y520, y616), Show passwords 32x32, Open from Google Drive 343x36. 18 of 27 controls under 44px.
- Done state (Nov 6 audit, *not re-measured; Protect/Download spend a trial*): Download 115x44 at y1004; result text "Checked: opens with your password . 3 pages . 5.6 KB . AES-256".
- Protect itself does not spend a trial use; Download does.
- A consent overlay (`fc-consent-root`) once blocked the Protect click at 375 in my Nov 6 run; the bar must not be hidden by it and the bar must not cover it.

## Outcomes
1. After a file is loaded and both passwords match, **Protect PDF is visible without scrolling** in the sticky bar (summary "1 file . password set . AES-256", button 48px). While passwords are empty or mismatched the button is disabled with the reason ("Enter the same password twice").
2. The optional "Also ask readers to block" group (Printing / Copying / Editing) folds into a 44px `<details>` so defaults stay one tap away; password and confirm fields stay in the first screen. Checkbox hit areas 44px.
3. After Protect, the page jumps to the result card and the bar becomes a full-width **"Download protected PDF . uses 1 trial use"**; password/options collapse to "Password options (applied)"; New / Save to Google Drive remain.
4. The bar sits above the anchor ad and never covers inputs, the result or the consent banner.
5. **Preserve every feature:** One file / Several files modes, password + confirm, Show passwords, permission toggles, Protect, Reset, strength message, AES-256 verification line, Download (1 trial use), New, Save to Google Drive, trial counter, Ad-free link, Share, favorites.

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
1. Load the tool at 375x812 and 390x844 (mobile, touch, signed out). Load the sample file from `/workspace/web-design/briefs-2026-12-06/samples/`. Wait 6s.
2. `[...document.querySelectorAll('body *')].filter(e=>getComputedStyle(e).position==='fixed'&&e.getBoundingClientRect().height>0)` must include a bar whose button text is "Protect PDF": button height >= 48, bar `rect.bottom === innerHeight - anchorHeight` (anchor 0 in headless), bar top >= innerHeight-100 (today: no bar; "Protect PDF" at y922 @375 / y922 @390 and 36px high).
3. The button is clickable with the page scrolled to the top (`elementFromPoint` at its centre returns the button, not the Feedback button, ad or consent overlay).
4. `scrollWidth === innerWidth`; page bottom content (About / ad slot) can be scrolled fully above the bar.
5. At 1440x900 there is **no** fixed bar and the inline button behaves as before.
6. (Needs one trial use, staging account) Run the action; the bar's button changes to the download state and says it uses 1 trial use; download works; the trial counter drops by exactly 1 (Apply/Convert/Protect themselves must not spend one).
7. With empty passwords the bar button is disabled and its summary says why; with matching passwords it enables. The permissions `<details>` opens and all three options work (a protected sample must refuse printing/copying/editing when the corresponding box is ticked, check in a PDF viewer).
8. Several-files mode keeps working with the bar (progress shown in the bar summary is optional).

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
Keep every unit; reserved slot after the Download/result block and before the footer; nothing between the password fields and Protect. Bar above the anchor.

## Out of scope (not approved)
The 44px pass on controls not touched by the bar, strength-meter move, batch progress, remembered defaults, Share/Save to Files.

## DONE / IN PROGRESS / BLOCKED
**DONE (live, verified Dec 6):**
- JSON-LD price is now 4.99 (correct); trial copy correct.

**IN PROGRESS:**
- PR #1 brief only, no code known.

**BLOCKED:**
- Anchor-ad clearance and the Download state need ads-enabled/real-device and a staging trial use.

## What Claude must do
1. Build the sticky Protect bar, the folded permissions and the post-Protect Download bar from the shared component.
2. Keep all features in outcome 5.
3. Verify with the tests above and send measured numbers.
