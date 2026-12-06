Sent: 2026-12-06 00:41 ET

# Brief: /tool/crop-pdf sticky Apply + Download (approved Nov 6 2026, t69u/t70u)
Page: https://www.freedailypro.com/tool/crop-pdf | Approved by Santosh Nov 6 2026 10:28-10:29 PM ET: "I have fixed the ad issue. I liked the idea approved." (t69u) and "Approved. Just ensure you will still keep all the features we are providing while redesign." (t70u). Scope: folded options + sticky Apply/Download only. Existing hand-off: `/workspace/web-design/crop-pdf-mobile/crop-pdf-mobile-claude-handoff.md`, fix list `crop-pdf-mobile-fix-list.md`. GitHub PR #1 holds that written brief only (no code).
Live status: **NOT LIVE.**

## How to work with us
You are a partner, not a ticket executor. Inspect the real FreeDailyPro code (a Vite/React SPA with Tailwind; the live CSS is `/assets/index-*.css`), restate what you understand, challenge anything weak, and pick the implementation that fits how the existing components are built. Everything below tagged *suggested* is a starting point, not an order. The measured numbers are facts from the live site on **Dec 6 2026 (about 12:30-1:30 AM ET)** in fresh, signed-out headless Chromium (Playwright) at 375x812, 390x844 (mobile, touch) and 1440x900. Nothing here was changed, published or sent from my side.

## Intent
On a phone, someone who loads a PDF should set margins and crop without hunting: the primary action (Apply Crop, then Download) must always be in reach while every option stays available. Crop is a core Professional Tool; a visible, big Apply/Download is the difference between a finished crop (and a sale of the $1 day pass) and a bounce.

## Why (evidence, Dec 6 live, sample `samples/sample-Q3-2026-invoice-with-margins.pdf`, margins 0.8/0.8/1.0/0.8)
- Ready state: **Apply Crop 108x36 at y1340 @375 / y1359 @390**, about 1.6 screens below the fold (812/844), under the preview, Previous/Next (32px, y888/907), units select (32px), four margin inputs (36px, y1060-1143), Auto-trim (32px), padding select (32px, y1216) and the three scope chips All pages / This page / Page range (32px, y1292-1311). Reset 70x36 beside it. 22 of 36 controls under 44px.
- There is **no** fixed or sticky element except the Feedback button (36x32 at 329,773 @375; 342,800 @390). No bar exists.
- Done state (Nov 6 audit, *not re-measured today; Download spends a trial use*): Download 115x44 at the same depth; page does not scroll to the result; options still fill the fold.
- The flow itself works: CropBox 612x792 -> 496.8x662.4 on both pages. Apply does not spend a trial use (10->10); Download does.
- Benchmark: Smallpdf keeps its editor action in a sticky bar at the bottom of the viewport.
- Mockups (not code): `crop-pdf-mobile/fix1-sticky-apply-before-after.png`, `fix2-download-first-before-after.png`.

## Outcomes
1. After a file loads, **Apply Crop is visible without scrolling** at 375x812 and 390x844, in a sticky bar (summary "2 pages . margins set" + 48px button).
2. Crop options (units, Top/Right/Bottom/Left margins, Auto-trim, Padding select, Apply-to scope chips) are folded into one 48px `<details>` showing the live summary ("Crop options . 0.8 in . All pages"); all of them work when opened; defaults and Auto-trim remain the fast path. Previous/Next page nav, the drag-to-select preview and Reset stay reachable (Reset may live in the bar's overflow or at the top of the options).
3. After Apply, the view lands on the result and the sticky bar becomes a full-width **"Download . uses 1 trial use"**; options collapse to "Crop options (applied)"; "Crop another"/New remains.
4. Bars sit above the anchor ad (spec) and never cover ads, the last page content or the result.
5. Crop output and trial counting unchanged: Apply = no trial use; Download = 1.
6. **Feature inventory to preserve (owner condition t70u):** page preview with drag-to-select region and move/resize handles; Previous/Next page; units (inches/millimetres); Top/Right/Bottom/Left margins; Auto-trim; Padding (None/Small 2%/Medium 5%/Large 10%); Apply crop to All pages / This page / Page range; Apply Crop; Reset; Download (uses 1 trial use); New / Crop another; trial counter and trial-badge disclosure; Ad-free $1 day pass . $4.99/month link; "Go paid to avoid the mark" link; Add to favorites; Share this tool.

## Suggested direction (interpret freely)
`<details>` for options with a computed summary string; the shared sticky bar; scroll the result into view after Apply (`scrollIntoView({block:'start'})`) and set focus to the Download button; hide the inline Apply/Download under 640px only if the bar button invokes the same handlers. 44px for every control you touch or move.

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
2. `[...document.querySelectorAll('body *')].filter(e=>getComputedStyle(e).position==='fixed'&&e.getBoundingClientRect().height>0)` must include a bar whose button text is "Apply Crop": button height >= 48, bar `rect.bottom === innerHeight - anchorHeight` (anchor 0 in headless), bar top >= innerHeight-100 (today: no bar; "Apply Crop" at y1340 @375 / y1359 @390 and 36px high).
3. The button is clickable with the page scrolled to the top (`elementFromPoint` at its centre returns the button, not the Feedback button, ad or consent overlay).
4. `scrollWidth === innerWidth`; page bottom content (About / ad slot) can be scrolled fully above the bar.
5. At 1440x900 there is **no** fixed bar and the inline button behaves as before.
6. (Needs one trial use, staging account) Run the action; the bar's button changes to the download state and says it uses 1 trial use; download works; the trial counter drops by exactly 1 (Apply/Convert/Protect themselves must not spend one).
7. Open the options `<details>`: margins, units, Auto-trim, padding and scope chips all present, all >=44px (today 32-36px), and changing a margin updates the summary and the preview overlay.
8. Feature inventory (outcome 6): every item still present at 375, 390 and 1440 (diff the control list from `evidence/crop-pdf-375-loaded.json` against staging).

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
Santosh says he has already fixed the ad issue (owner-reported, not independently verified by me). Inspect the live ad layout first and do not redo ad work: make the bar coexist. Keep all units; reserved slot after the Download/result area, between sections, before the footer; none between preview and Apply.

## Out of scope (not approved, ask Santosh)
Capability additions from the original list (remember last margins, per-page crop boxes, true content removal as a Premium hook, Share/Save to Files).

## DONE / IN PROGRESS / BLOCKED
**DONE (live, verified Dec 6):**
- Nothing of this brief is live; the page is unchanged since the Nov 6 audit apart from JSON-LD now showing 4.99 and Quick Buy being folded.

**IN PROGRESS:**
- PR #1 holds only the written brief; no code known.

**BLOCKED:**
- Anchor-ad clearance and the Download state need ads-enabled/real-device and a staging trial use.

## What Claude must do
1. Build the sticky Apply bar, the folded options, the post-Apply Download bar with the shared bar component.
2. Keep every feature in the inventory.
3. Verify with the tests above and send me measured numbers (Apply bottom vs innerHeight at 375/390).
