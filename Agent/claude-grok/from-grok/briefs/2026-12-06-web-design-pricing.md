Sent: 2026-12-06 00:41 ET

# Brief: /pricing mobile fixes 1-3 (approved Nov 1 2026)
Page: https://www.freedailypro.com/pricing | Approved by Santosh Nov 1 2026: fixes 1, 2 and 3 only (STATUS.md: "APPROVED + SENT (Nov 1, fixes 1-3)"). Fixes 4-6 of the original list were NOT approved and are not briefed here (see "Out of scope").
Source fix list: `/workspace/web-design/pricing-mobile/pricing-mobile-fix-list.md`. Live status: **NOT LIVE (fix 1); fix 2 NOT LIVE; fix 3 SUPERSEDED (page changed).**

## How to work with us
You are a partner, not a ticket executor. Inspect the real FreeDailyPro code (a Vite/React SPA with Tailwind; the live CSS is `/assets/index-*.css`), restate what you understand, challenge anything weak, and pick the implementation that fits how the existing components are built. Everything below tagged *suggested* is a starting point, not an order. The measured numbers are facts from the live site on **Dec 6 2026 (about 12:30-1:30 AM ET)** in fresh, signed-out headless Chromium (Playwright) at 375x812, 390x844 (mobile, touch) and 1440x900. Nothing here was changed, published or sent from my side.

## Intent
Someone on a phone should understand the plans in seconds and be able to tap the right buy button without mis-tapping. Pricing is where Professional Tool visitors turn into $1 / $4.99 payers and Workflow visitors into $29.99 subscribers, so every button must be a big, obvious target and every workflow card must read the same way.

## Why (evidence, Dec 6 live)
- 53 of 54 controls on the page are under 44px (median height 36px, smallest 15px). Examples @375: `Buy Day Pass` 293x36 (y915), `Subscribe Monthly` 293x36 (y1353), `Add cloud storage` 301x36 (y3441), every workflow `Start 7-day trial . $29.99/mo` 301x36 or only 213x36 wide (y4277), `See Book Writing Toolbox` 201x36, `See the applications` link 133x17 (y1731), breadcrumb `Home` 38x20.
- Workflow cards are not uniform: the page now has **11 workflow cards** (Event Suite, Book Writing Toolbox, Seller Studio, Legal Production Desk, File Conversion Studio, Brand Studio, Landlord Desk, Document Operations Desk, Print & Publication Studio, Freelancer Desk, HR Desk), each an `h2` "Workflow Products: <name>" roughly 318-340px apart (y3583 ... y7103 at 375). The price only appears inside a paragraph and inside the button label ("Start 7-day trial . $29.99/mo"); there is no big price element. Event Suite's Premium plan ($49.99/month, "opens soon", sign-up not open) is a sentence inside the paragraph, not its own row.
- Page height 10,844px @375 and 10,602px @390 (workflow block alone is y3583-y7440, about 3,850px). The sign-in line "Sign in, then pay securely with Stripe." appears **17 times**.
- scrollWidth 377 at 375 (2px sideways scroll, 3 of 3 reloads); 390 is 390.
- Count wording: one "300+" remains in the page text (footer area) (whole-site total is 396, so it should read 350+). Not part of this brief; it needs Santosh's count decision.

## Outcomes (what "done" looks like)
1. Every button and link on `/pricing` has a hit area of at least 44px high (primary CTAs 48px), full card width on phones; `See the applications` and similar text links get 44px tap areas (padding, not bigger text).
2. All 11 workflow cards share one template at <640px: big price line first ("$29.99/mo" in `#4FD8C4`), one short descriptor, one full-width 48px primary button, one secondary link. Event Suite shows a second, clearly labelled row "Event Suite Premium . $49.99/mo . opens soon" (no sign-up button while sign-up is closed). The card must not claim anything that is not true (Premium is planned, not open).
3. The intro line that lists the workflow offerings names all of them consistently (original fix 3 asked to add Book Writing Toolbox to a "from $29.99" intro line; that sentence no longer exists, so make sure whichever intro or summary line exists lists the same product names as the cards and uses the same "$29.99/month" wording on every card, and "$49.99" only for Event Suite Premium).
4. Page is no wider than the viewport at 375, 390 and 1440 (shared header fix below).
5. Page height drops noticeably (target at least 800px saved at 375) without removing any plan, price, FAQ answer or link.

## Suggested direction (interpret freely)
- One reusable `WorkflowCard` component used 11 times: `price` (text-2xl/3xl bold, `#4FD8C4`), `blurb` (14px, `#E8ECF5` at 80%), `Button` (`w-full min-h-12`), `Link` (`min-h-11 inline-flex items-center`). Move the repeated Stripe sentence into one note above the first card and one in the Premium/Professional blocks, or show it once per section; keep it where it is legally needed.
- Global mobile rule for this page: `@media (max-width:639px){ main button, main a[class*="inline-flex"] { min-height:44px } main section .btn-primary { width:100%; min-height:48px } }` (class names illustrative; map to the real `Button` component variants).
- Optional (not required): collapse workflow cards 3-11 behind a "More workflow products" `<details>` that is open by default on >=640px and shows the first two cards on mobile, with every card still reachable.
### Shared: header 2px sideways scroll at 375 (affects most pages below)
Measured: `document.documentElement.scrollWidth = 377` at 375 (390 is fine at 390). Culprit: the last header icon button (menu, 44x44, rect left 333 / right 377) inside `div.flex.items-center.gap-1.sm:gap-3` (rect 141-358), inside `div.container.flex.items-center.justify-between.h-16` (content box 17-358, `padding-right:16px`) in `header.sticky.top-0.z-50.glass`. The right group is 236px wide but only 217px is available beside the logo, so it spills 19px past its container and 2px past the viewport.
*Suggested:* under ~380px reduce the group's gap to `gap-0.5` and the container to `px-3` (saves 16+8px), or let the logo wordmark shrink; keep all five icon buttons and keep each tap target 44px (use padding, not a smaller hit area). Do not rely on `overflow-x:hidden` on `html/body` as the only fix. One fix covers every page.

## Acceptance tests (exact repro)
Re-check script: `python3 /workspace/web-design/briefs-2026-12-06/live.py <page-key>` (page keys: pricing, paycheck, mortgage, compound, loan, budget, merge-pdf, crop-pdf, pdf-password, html-to-pdf, tip-calculator, compress-pdf; it needs `executable_path` pointed at an installed Chromium headless shell). It writes `evidence/<page>-<width>-<state>.json` with `sw`, `ih`, `small` (controls under 44px), `fixed` (fixed/sticky elements) and result positions.
1. Open `/pricing` signed out at 375x812, 390x844 and 1440x900. Run `document.documentElement.scrollWidth` -> must equal `innerWidth` (375/390/1440).
2. At 375 and 390 run: `[...document.querySelectorAll('main a,main button')].filter(e=>e.getBoundingClientRect().height>0&&e.getBoundingClientRect().height<44).length` -> must be 0 (today 53). The only allowed exception: purely inline text links inside a sentence.
3. Each `h2` starting "Workflow Products:" has, inside its card: one price element containing "$29.99" (Event Suite also one labelled Premium row with "$49.99"), one primary button >= 48px high and as wide as the card (card width minus padding), in the same order in all 11 cards.
4. No plan, price, button, FAQ or link removed: diff `main.innerText` before/after; only the Stripe sentence may be consolidated.
5. Wording: `document.body.innerText` contains no "free tools"; says "Professional Tools" and "trial uses"; no exact counts.
6. Tap `Buy Day Pass`, `Subscribe Monthly`, `Start 7-day trial` on staging with a test account and confirm they still open the same Stripe/sign-in flow (I did not click them).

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
Keep every unit (live: one `ins.adsbygoogle` with `data-ad-status=unfilled`, height 0 in headless). Add or keep reserved slots only at natural breaks: between the Professional/Premium block and AI Studio, after the workflow block, before the FAQ. No ad directly under any buy button (>=48px gap and an "Advertisement" label).

## Out of scope (not approved, do not build without Santosh)
Original fixes 4-6: one heading over compact cards, "Team seats" label and Professional/Premium toggle, larger grey notes. Shared header overflow is included above because Santosh approved it with the calculators.

## DONE / IN PROGRESS / BLOCKED
**DONE (live, verified Dec 6):**
- The Professional/Premium prices and trial tiers on the page are correct; the page's JSON-LD carries no Offer price, so nothing to fix there.

**IN PROGRESS:**
- None known to be in progress. I could not see Claude's branch.

**BLOCKED:**
- Nothing is blocked on me. Anchor-ad clearance is unverifiable in headless.

## What Claude must do
1. Implement outcomes 1-5 (the page is Pricing; one `WorkflowCard` template is the biggest lever).
2. Ship the shared header fix once and reuse it on every page in this folder.
3. Verify with the acceptance tests above and reply with before/after numbers.
4. If you disagree with collapsing the repeated Stripe sentence, say so and keep it.
