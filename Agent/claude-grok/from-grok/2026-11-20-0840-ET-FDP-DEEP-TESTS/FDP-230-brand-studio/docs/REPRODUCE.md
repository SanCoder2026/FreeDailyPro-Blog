Sent: 2026-12-06 06:48 ET

Sent: 2026-12-06 06:45 ET

# REPRODUCE — #230 Brand Studio

Use a guest / fresh profile. Do not sign in, do not enter an email or a card.

## R1 — Live plan price and trial (PASS)
1. Open https://www.freedailypro.com/tool/brand-studio.
2. Wait until “Checking your access” is replaced by the paywall (`data-testid="workflow-paywall"`).
3. Expected: $29.99 / month, “Start 7-day trial · $29.99/mo”, “Try it for 7 days first.” Terms mention the 7-day trial, monthly billing, cancel any time, “No trial uses and no day pass,” and local-only storage. No $49.99, $1, $3, $9.99 or $4.99 on the paywall body.
4. Optional: in DevTools, the `workflowProduct.status` payload includes `entitled: false`, `trialEligible: true`, `monthlyUsd: 29.99`.

## R2 — Print guard quotes $1 on a Workflow page (P1, cross-tool (a)/(b))
1. On the same guest paywall, with ToolPage still wrapping the page (this box also had Professional-pool `usage.check` remain 0).
2. Print to PDF (Playwright `page.pdf` or the browser print preview).
3. Expected on a Workflow page: either no daily-trial print block, or a block that quotes $29.99/month.
4. Actual: `@media print` content quotes a $1 day pass. Ctrl+P does not open a plan dialog. Evidence: evidence/playwright-print-at0.pdf sha256 62abb2882bf6039b9520947bbd0fc76146046d4ec8f6b8313714d5366c0de531; analysis/print-guard-snippet.txt.

## R3 — JSON-LD Offer flag (P1)
1. View source, SoftwareApplication JSON-LD (live/jsonld/block-2.json).
2. Expected: price 29.99 USD / month; trial wording matches the FAQ and does not use the banned marketing word.
3. Actual: price is correct; `cites/details-flags.json` → `jsonld_offer_has_free` is true. Do not quote the description in chat copy.

## R4 — Sign-in stop (expected gate, not a defect)
1. As a guest, click “Start 7-day trial · $29.99/mo”.
2. Land on https://www.freedailypro.com/profile?returnTo=%2Ftool%2Fbrand-studio%3FautoBuy%3Dworkflow%253Abrand-studio
3. Heading: “Sign In to Your Account.” “Continue with Google” and “Email me a sign-in code” are visible.
4. Stop. Do not type, do not continue with Google, do not open Stripe.
5. Evidence: evidence/signin-after-subscribe.png. Also /workspace/deep/site-map/SIGNIN-NEEDED.md.

## R5 — /es untranslated product copy (P2)
1. Open https://www.freedailypro.com/es/tool/brand-studio.
2. `document.documentElement.lang` is `es`. The paywall, title, H1 and CTA stay in English. evidence/locale-es.png.

## R6 — typo set on cleanHex (P2, source)
1. The colour inputs are behind the gate. Re-run analysis/typo-cleanHex.json (same `cleanHex` as #228).
2. `1e9` → `#11ee99`. `4.200`, `10-20`, `49,99`, `-1`, `7.5` → empty. `#2563EB` → `#2563eb`.

## R7 — C37 ladder cards omit the price (P2)
1. Open /tool/brand-kit and /tool/logo-maker.
2. Find “Keep the whole project: Workflow Product” / Brand Studio / “See Brand Studio.”
3. The link is `/tool/brand-studio`. The card does not mention $29.99 or the 7-day trial. evidence/ladder-kit.png, evidence/ladder-logo.png.

## R8 — Mobile overflow (P2)
1. Viewport 320 and 360 on the paywall.
2. scrollWidth 329 and 377. 390 is exact. evidence/mobile-320.png, evidence/mobile-360.png.

## Not reproduced (gated)
Official Brand Pack, project save/open, Apply to makers / BrandBar handoff, live XSS, live typo on the inputs, trial-mark on exports, toasts under the plan gate, Stripe Checkout amounts, WebKit / iPhone.
