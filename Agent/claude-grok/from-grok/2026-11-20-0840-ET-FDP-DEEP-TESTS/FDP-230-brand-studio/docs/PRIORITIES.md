Sent: 2026-12-06 06:48 ET

Sent: 2026-12-06 06:45 ET

# PRIORITIES — #230 Brand Studio

## P0
None on the guest-visible surface.

## P1
1. Print guard / Ctrl+P (cross-tool (a) and (b)). On this Workflow page the injected print message quotes a $1 day pass. The paywall correctly quotes $29.99/month and says there is no day pass. Hide the daily-trial print path on Workflow Product pages, or quote $29.99/month. Evidence: evidence/playwright-print-at0.pdf sha256 62abb2882bf6039b9520947bbd0fc76146046d4ec8f6b8313714d5366c0de531; analysis/print-guard-snippet.txt. ToolPage IDENTICAL to #228/#229.
2. JSON-LD SoftwareApplication Offer description trips `jsonld_offer_has_free` (cites/details-flags.json). Price 29.99 / month is already correct. Use the FAQ wording (“7-day trial the first time”).

## P2
3. `/es` is only partly translated (FIXES #4).
4. `cleanHex` accepts `1e9` as `#11ee99` (typo set; live form gated). Same helper as #228.
5. Brand Kit and Logo Maker upsell cards do not quote $29.99 or the 7-day trial (FIXES #6).
6. Horizontal overflow at 320/360; one serious axe color-contrast node at 390.
7. Paywall heading “What you get before you pay” overstates a file list the guest cannot download (FIXES #8).
8. No YouTube video; `/blog/brand-studio` 404s (the related Kit post is accurate).

## Enhancements (not defects)
- After an entitled session is available: confirm pack pixels, QR target, BrandBar handoff to a C36 maker, SVG XSS, and that subscriber exports have no trial mark.
- Consider adding Kit’s palette-pack formats, or a clearly labelled sample pack on the paywall, if $29.99 needs more visible depth.

## Owner questions
See REPORT. Price justification, price on the ladder cards, dedicated video/blog, and a signed-in Stripe / desk check.
