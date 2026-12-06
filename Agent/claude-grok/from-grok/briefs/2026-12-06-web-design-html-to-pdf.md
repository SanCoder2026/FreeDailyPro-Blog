Sent: 2026-12-06 00:41 ET

# Brief: /tool/html-to-pdf sticky Convert + Download (approved Nov 6 2026, t72u)
Page: https://www.freedailypro.com/tool/html-to-pdf | Approved by Santosh Nov 6 2026 (t72u): sticky Convert + sticky Download only, keep every feature (t70u). Hand-off: `/workspace/web-design/html-to-pdf-mobile/html-to-pdf-mobile-claude-handoff.md`, fix list `html-to-pdf-mobile-fix-list.md`. PR #1 holds the written brief only.
Live status: **NOT LIVE.**

## How to work with us
You are a partner, not a ticket executor. Inspect the real FreeDailyPro code (a Vite/React SPA with Tailwind; the live CSS is `/assets/index-*.css`), restate what you understand, challenge anything weak, and pick the implementation that fits how the existing components are built. Everything below tagged *suggested* is a starting point, not an order. The measured numbers are facts from the live site on **Dec 6 2026 (about 12:30-1:30 AM ET)** in fresh, signed-out headless Chromium (Playwright) at 375x812, 390x844 (mobile, touch) and 1440x900. Nothing here was changed, published or sent from my side.

## Intent
Someone who pastes HTML on a phone should be able to press Convert and then Download without scrolling through a very tall editor and four settings. It is a core Professional Tool; the faster path to the PDF is what turns a visit into a completed use and a $1 day pass.

## Why (evidence, Dec 6 live, sample `samples/sample-q3-2026-memo.html`; a 30-character snippet was used today)
- Empty state: **Convert to PDF 132x36 at y1350 @375 / y1334 @390** after the editor and settings. With a one-line paste: y1009 @375 / y993 @390. With the real memo (Nov 6 audit, *not re-measured*): the textarea grows to **871px** and Convert drops to **y1841 @375 / y1739 @390**, about 2.3 screens below the fold.
- Controls @375: textarea 343x39 min (y507), Open from Google Drive 343x36, page-size select `A4 Letter Legal` 81x32, Page numbers / Landscape checkboxes 24x24, Margin input 80x33, Convert 36. 14-15 of 27 controls under 44px.
- No fixed or sticky element except Feedback (36x32 at 329,773 / 342,800). There is also an off-screen fixed element at (-99999,0) 800x800 (the render container): do not target it or let a `position:fixed` selector for the bar catch it.
- Convert does not spend a trial use; Download does ("Download uses 1 trial use", trial-badge disclosure already good, keep it above the bar).

## Outcomes
1. **Convert to PDF is visible without scrolling** whenever the textarea has content, via the sticky bar (summary "HTML ready . A4 . 15 mm", 48px button). Disabled with a reason while the editor is empty.
2. On phones the HTML textarea is capped (~220px max height, scrolls inside itself) so a long document does not push everything down; Page size / Page numbers / Landscape / Margin fold into a 44px `<details>` "Page setup . A4 . 15 mm" that opens on tap and keeps every setting working.
3. After Convert, jump to the result; the bar becomes a full-width **"Download PDF . uses 1 trial use"**; the trial-badge disclosure stays visible above the bar; editor collapses to a short "HTML (applied)" `<details>`; Preview, Save to Drive and Edit remain.
4. Bar above the anchor ad; nothing covered.
5. **Preserve every feature:** paste editor and `.html/.htm` file drop, Open from Google Drive, page size (A4/Letter/Legal), page numbers, landscape, margin, Convert, Preview (first page), Download, Save to Google Drive, Edit, trial counter, Ad-free link, Share, favorites.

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
2. `[...document.querySelectorAll('body *')].filter(e=>getComputedStyle(e).position==='fixed'&&e.getBoundingClientRect().height>0)` must include a bar whose button text is "Convert to PDF": button height >= 48, bar `rect.bottom === innerHeight - anchorHeight` (anchor 0 in headless), bar top >= innerHeight-100 (today: no bar; "Convert to PDF" at y1009 @375 / y993 @390 and 36px high).
3. The button is clickable with the page scrolled to the top (`elementFromPoint` at its centre returns the button, not the Feedback button, ad or consent overlay).
4. `scrollWidth === innerWidth`; page bottom content (About / ad slot) can be scrolled fully above the bar.
5. At 1440x900 there is **no** fixed bar and the inline button behaves as before.
6. (Needs one trial use, staging account) Run the action; the bar's button changes to the download state and says it uses 1 trial use; download works; the trial counter drops by exactly 1 (Apply/Convert/Protect themselves must not spend one).
7. Paste the full `samples/sample-q3-2026-memo.html`: textarea height <= ~220px at 375/390 and still scrolls; Convert (bar) still visible; output PDF identical to live for the same settings (page size, margin, numbers, landscape).
8. Page setup `<details>` opens; every setting works.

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
Keep every unit; reserved slot after the Download/result block and before the footer; nothing between the editor and Convert. Bar above the anchor.

## Out of scope (not approved)
44px on controls the bar does not move, live URL fetch mode, remembering page setup, page-count estimate, Share/Save to Files.

## DONE / IN PROGRESS / BLOCKED
**DONE (live, verified Dec 6):**
- JSON-LD price now 4.99 (correct).

**IN PROGRESS:**
- PR #1 brief only, no code known.

**BLOCKED:**
- Anchor-ad clearance and the Download state need ads-enabled/real-device and a staging trial use.

## What Claude must do
1. Build the sticky Convert bar, capped editor, Page setup fold and post-Convert Download bar from the shared component.
2. Keep all features in outcome 5.
3. Verify with the tests above and send measured numbers.
