Sent: 2026-12-06 06:48 ET

Sent: 2026-12-06 06:45 ET (America/New_York)

# REPORT — #230 Brand Studio

## Intent
Test Brand Studio as a Workflow Product on the C37 ladder (Logo Maker and Brand Kit are Premium; this page should be the paid project layer). Live-verify the plan price and trial terms. Judge what the Workflow actually adds over Kit + Logo, whether server-save claims are honest for a guest, whether Kit/Logo engines are reused, and whether the depth supports $29.99 or $49.99/month.

## Why it matters
A Workflow Product is a separate monthly plan. If the page quotes a $1 or $3 day pass, if the Offer in JSON-LD is wrong, or if “server save” is advertised but a guest only gets a local file, the person is being sold the wrong product.

## Outcomes (guest / fresh profile)
- Live tier is **Workflow Product, $29.99/month, 7-day trial the first time**. Not $49.99. The paywall, FAQ, JSON-LD Offer price, `workflowProduct.status.monthlyUsd`, and the related blog post all agree on $29.99. Terms: billed monthly, cancel any time, access to the end of the paid month, **no trial uses and no day pass**.
- A guest sees the paywall only. The desk is behind `WorkflowProductGate`. “Start 7-day trial · $29.99/mo” goes to `/profile?returnTo=/tool/brand-studio?autoBuy=workflow:brand-studio`. Stopped at “Sign In to Your Account” (Google or emailed code). Nothing was entered. Stripe was not reached. Logged in `/workspace/deep/site-map/SIGNIN-NEEDED.md`.
- Server-save claims are **honest**: FAQ, Details, Privacy, paywall terms and `useDeskProject` all say the brand is a file on the person’s device and nothing is stored on the site’s servers. There is no multi-brand library, no team sharing, no templates, no cloud project. Tab state is lost unless the person saves `<name>.fdp-brand-studio.json`.
- What the Workflow adds over Kit + Logo (from source + advertised pack, not from a live export): one project file, a change log (CSV), a Brand Pack ZIP (guide PDF, 3.5×2 in business-card PDF, four social SVG sizes, email signature, CSS variables, `.fdp-brand.json`, optional QR, manifest with SHA-256), a six-pair contrast report, Apply to makers (Business Profile + shared brand store). It does **not** generate a logo (points at Logo Maker) and does **not** reuse the Kit ZIP extras (Office / Canva / GPL palettes) or the Logo Maker `logoPack` engine.
- C37 ladder is explicit in both directions: Kit and Logo have a “Keep the whole project: Workflow Product / Brand Studio / See Brand Studio” card (no price on the card). Studio’s “Try one step first” links Brand Kit, Contrast Checker, and Logo Maker (labelled Premium Application).
- P0: none on the guest-visible surface. P1: print guard still quotes $1 (cross-tool (a)/(b), worse here because a Workflow page must never show $1/$3); JSON-LD Offer description trips `jsonld_offer_has_free`.

## Live tier (do not assume)
| Signal | Result |
|---|---|
| TEST-ORDER / tools.csv | Workflow Product; catalog blurb “Monthly plan with a 7-day trial.” |
| Breadcrumb | Home > Workflow Products > Brand Studio |
| Paywall | $29.99 / month; “Start 7-day trial · $29.99/mo”; “Try it for 7 days first.” No $49.99, $3, $1, $9.99 or $4.99 on the paywall body. |
| `workflowProduct.status` | `signedIn: false`, `entitled: false`, `trialEligible: true`, `hasSubscription: false`, `monthlyUsd: 29.99` |
| FAQ “How does the subscription work?” | $29.99 a month, 7-day trial the first time |
| JSON-LD SoftwareApplication Offer | price 29.99, priceCurrency USD, unitCode MON. Description trips `jsonld_offer_has_free` (see FIXES #3). |
| `usage.check` (still fired by ToolPage) | `allowed: false`, `usageToday: 10`, `limit: 10`, `tier: "professional"` — this is the Professional daily pool, not Studio access. Studio has no daily trial count. |

Guest product context device id: `1296d51a-bc96-4747-87b7-086d83fe9f47` (America/New_York session). Other contexts (mobile /es / Firefox) also opened `entitled: false` with new device ids (evidence/px230-results.json). No 5-context hunt was required: there is nothing to meter on a guest visit.

## What a guest can and cannot do
Can: read the plan, feature list, pack inventory, Try-first links, Details, FAQ; follow Brand Kit / Logo Maker / Contrast Checker; start the trial CTA as far as sign-in.
Cannot: type a brand, upload a logo, run contrast, apply to makers, build a pack, save or open a project file, or see ProfileBar on the desk.

## Workflow vs Kit + Logo (layering)
| Piece | Reused? | Notes |
|---|---|---|
| `logoFile` | IDENTICAL to #228 | Local-only logo → data URL |
| `ProfileBar` | IDENTICAL to #228 | Mounted inside the entitled DeskFrame only |
| `brandColor` (`contrast`, `readableOn`, `FONT_PAIRS`, `round1`) | Same module #228 uses (source SHA256 1441ea36eefbca7649606c0fc57118f58918cf8466bb83bfcc4f7184e31903e6) | Contrast verdicts: pass ≥4.5, large-only ≥3, else fail |
| `brandTokens` / `getBrandStore()` | Same store as Kit (`fdp-brand-tokens-v1`) | `apply()` writes the store and a Business Profile patch. Live handoff UNVERIFIED-GATED |
| `useExportGate` / daily `checkExport` | Not loaded | Once entitled, `downloadBlob(..., { free: true })` for the pack, log and project file (unmetered; intended for a subscription) |
| `logoPack` (#229) | Not loaded | No icon library, no logo generation, no favicon/ICO pack |
| Brand Kit ZIP builders (Office, Canva, GPL, extract-from-logo) | Not used | Studio pack is a different set: guide, card, social SVG, signature, CSS, brand file, QR, manifest |
| BrandBar component | Not loaded on this page | Handoff is the shared store, not the BrandBar UI |

Source of record: `src/BrandStudio.tsx`, `src/brandStudio.ts`, `src/brandStudioPdf.ts`, `src/DeskFrame.tsx`, `src/WorkflowProductGate.tsx`. Wrapper SHA256 `c4ea1db549c3d2635aeb10cf6b2d8d97f72a265dfeb10c8ec8953805deeb60c2`.

## Exports (source; official files UNVERIFIED-GATED)
Brand Pack (`textPackFiles` + PDFs + QR):
- `brand-guide.pdf` via `buildSimplePdf` (colours, contrast table, fonts, voice, contact). Footer names Brand Studio. Fonts are named, not embedded (Details already say this).
- `business-card.pdf`: 252×144 pt = 3.5×2 in, front and back. Uses brand colours and optional logo embed.
- Social SVG (exact): 800×800, 1080×1080, 1500×500, 1200×630. Name/tagline go through `esc()` (`& < > "`). Live XSS UNVERIFIED-GATED; the helper itself escapes.
- `email/email-signature.html`, `colours/brand-colours.css`, `<slug>.fdp-brand.json`, optional `logo/logo.png|jpg`, `qr/brand-qr.svg` for website or mailto, plus manifest.json/csv with size and SHA-256.
- Project file: `<stem>.fdp-brand-studio.json`. Change log: `brand-log.csv`.
- No trial-mark call in `brandGuidePdf` / `businessCardPdf` / `socialCardSvg`. Once entitled, exports are unmetered. Whether a subscriber still gets a mark is UNVERIFIED-GATED.
- Toasts: `toast.success("Brand Pack built")` / “Project saved…” run after `downloadBlob`. A guest never reaches those buttons, so there is no false ‘downloaded’ toast under the plan gate. Inside the subscription, there is no daily cap.

## Privacy
Details and the gate terms: everything runs in the browser; the logo and brand stay on the device; nothing is uploaded or stored on the site’s servers. Project state is in-tab (`useState`) until Save. Logo accept list is png/jpeg/webp/svg. No upload API was called from the guest session (scripts/px230.mjs network filter). Honest for a guest.

## Charging / payment path
Not a 2/day tool. Subscribe as a guest → sign-in (recorded), then intended Stripe Checkout for `workflow:brand-studio` (not tested). Print: cross-tool (a)/(b), expected price on this page is $29.99/month, actual guard is $1. Paywall itself is priced correctly.

## SEO / locales / blog / video
- Title, meta, H1 “Brand Studio”, canonical, hreflang en/es/x-default, OG/Twitter present. No robots meta (same pattern as sibling tools). HTTP 200. JSON-LD: WebSite, Organization, SoftwareApplication (Offer $29.99/month — price correct, description flag), FAQPage (5 questions, accurate vs the paywall), BreadcrumbList (Workflow Products).
- `/blog/brand-studio` is 404. Related post `/blog/logo-colours-and-print-files-from-one-brand-kit` describes Studio vs Kit, $29.99, 7-day trial, local project file, and “does not invent a new mark.” Accurate. `blog_logo_colours_has_free` is false.
- No YouTube embed. Catalog video field is `n`. youtube/video-flags.json: `video_present: false`. Frame-review N/A.
- `/es`: lang=es, body of the product is English (FIXES #4).

## Accessibility / mobile
Desktop axe (wcag2a/aa/21aa): 0 violations. 390 px: one serious `color-contrast`. Horizontal overflow at 320/360. Firefox shows the same $29.99 paywall.

## Completeness vs Frontify, Canva Brand Kit (Pro), Looka Brand Kit
Frontify is a team DAM and guideline portal (roles, hosted assets, live website compliance). Canva Brand Kit (Pro) applies the kit inside a full design editor with brand controls and sharing. Looka’s brand-kit subscription is sold with logo generation and a broader template shop. Brand Studio is a single-user, local-file project: contrast, a modest pack, and a handoff into this site’s makers. That is a real, narrower job, and the page does not claim team/cloud features. Whether $29.99/month is the right price for that narrower job is an owner question (see below). $49.99 is not what the live page sells.

## AI demand
Demand for a consistent brand pack is high. This product is structured (tokens, contrast, files), not an AI logo generator — and it correctly defers logo invention to Logo Maker. That split is sound.

## Duplicates / merge (C37 close)
Keep all three. Logo Maker (Premium) invents a mark. Brand Kit (Premium) extracts a starter kit and a brand file. Brand Studio (Workflow) is the project + pack + log + apply-to-makers layer, on its own plan. Do not merge Studio into Kit: the gate and the price are different. The ladder links exist; the Kit/Logo cards should also quote $29.99 (FIXES #6). Studio does not fully “combine” Kit + Logo engines (no logoPack, no Kit palette pack). That is acceptable if the upsell promise is “project and pack,” not “Kit plus Logo in one editor.”

## Owner questions (not defects)
1. Is $29.99/month justified by a local project file, contrast table, change log, and a pack that is thinner than Brand Kit’s already-Premium ZIP, plus a business card and social SVGs — with no server save, no multi-brand, no team, and no logo generation?
2. Should the Kit and Logo upsell cards quote $29.99/month and the 7-day trial, so the ladder price is visible before the click?
3. Should this Workflow Product have its own tutorial video and a dedicated blog slug? The related Kit post is accurate; `/blog/brand-studio` 404s.
4. After sign-in (owner only), does Stripe show $29.99 and a 7-day trial, and does the desk behave as the source describes (pack contents, BrandBar handoff, typo/XSS, no trial mark for a subscriber)?

## The 22 checks

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PARTIAL | Paywall, pricing, FAQ and Try-first links work. The desk itself is sign-in gated (expected for a Workflow trial). Official exports UNVERIFIED-GATED. |
| 2 | Completeness | PARTIAL | Honest local project + pack + contrast + handoff. Narrower than Frontify / Canva Pro / Looka. Missing team, cloud, templates, logo generation (the last is documented). |
| 3 | Ease of use | PASS | Guest path is one CTA. Feature list and pack inventory are clear. Heading “What you get before you pay” is slightly ahead of what a guest can actually get (FIXES #8). |
| 4 | Layout | PASS | Paywall is clean (evidence/desktop-guest-gate.png). |
| 5 | Payment process | PARTIAL | CTA leads to the email / Google sign-in prompt. Stopped there. Stripe not reached. |
| 6 | Information correct | PARTIAL | FAQ, Details, paywall price and blog agree. JSON-LD Offer description trips `jsonld_offer_has_free`. Print guard quotes $1. |
| 7 | Indexing | PASS | HTTP 200, canonical, no robots noindex. |
| 8 | SEO | PARTIAL | Title, H1, canonical, hreflang, OG, FAQPage, Offer price 29.99 are in place. Offer description flag. Title/H1 not translated on /es. |
| 9 | Blog | PARTIAL | No dedicated `/blog/brand-studio`. Related Kit post is accurate on price, trial, local file, and scope. |
| 10 | YouTube exists | FAIL | No embed; catalog `n`. |
| 11 | FAQ / usage guide | PASS | Five FAQs match the live product. Details on limits (fonts not embedded, no logo invention, local file) are honest. |
| 12 | Video shows current capabilities | N/A | No video to review. |
| 13 | Storage | PASS | Honest: local project file only; in-tab until Save. Guest cannot exercise Save/Open. |
| 14 | Sharing | N/A | No team share. Share-this-tool chrome only. |
| 15 | Downloads | N/A | Guest cannot build a pack. Source of the pack is documented above. |
| 16 | Usage count | N/A | No daily trial. `usage.check` still reports the Professional pool (10/10). The print guard wrongly treats that as this product’s cap (FIXES #1–#2). |
| 17 | Categorization in section | PASS | Design & Marketing, C37. |
| 18 | Correct site section | PASS | Workflow Products breadcrumb; also listed with the design-tools category. |
| 19 | AI need / demand | PASS | Demand for a brand pack is real; this is a structured pack, not an AI generator. |
| 20 | Not full-featured / merge? | PARTIAL | Keep the three-rung ladder. Do not merge into Kit. Handoff and price-on-card gaps remain. |
| 21 | Not useful / remove? | PASS | Useful as the Workflow rung. Do not remove. |
| 22 | Duplicates | PASS | Related to Kit and Logo by design. Ladder is the right model. |

## Evidence index
- evidence/desktop-guest-gate.png, firefox-guest-gate.png, locale-es.png, mobile-320/360/390.png
- evidence/signin-after-subscribe.png (stopped at /profile)
- evidence/ladder-kit.png, ladder-logo.png
- evidence/playwright-print-at0.pdf sha256 62abb2882bf6039b9520947bbd0fc76146046d4ec8f6b8313714d5366c0de531
- evidence/px230-results.json, analysis/print-guard-snippet.txt, analysis/typo-cleanHex.json, analysis/js-hashes.md
- cites/details-flags.json, cites/faq.txt, live/jsonld/block-2.json
- youtube/video-flags.json
