Sent: 2026-12-06 06:42 ET

Sent: 2026-12-06 06:41 ET

# #229 INSTRUCTIONS — Logo Maker

For Claude. Guest-facing Premium application at https://www.freedailypro.com/tool/logo-maker (2 trial uses/day, $3 day pass, $9.99/month — live-verified). Do not put the banned marketing word, or any offline-capability claim, in user-facing copy, video titles, captions, PDF/SVG text or placeholders. Do not add the owner’s name to files. Cut briefs from docs/FIXES.md.

`useExportGate-DHT3Xr26.js` is bit-identical to #228. Colour luminance comes from the same `brandColor.ts`. This page does not load BrandBar or write `fdp-brand-tokens-v1`. Cross-tool items (a) and (b) are in `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`. For this live Premium page the print-guard should quote $3.

## Must fix

1. **Cross-tool (a) and (b) (P1).** See the consolidated list. Evidence: evidence/playwright-print-at0.pdf sha256 5d82cdb44a2c15644aff7dee4119fd61cec278d5c0143518b18178c731188bc0 and analysis/print-guard-snippet.txt.

2. **Walkthrough (P1).** Replace `KRoAYZz2kOs`. The live YouTube title, the title card (s001.jpg) and the end cards use the banned marketing word (`video_title_has_free`; do not quote them). State 2/day and $3 / $9.99, and show the ZIP pack, four variants and font outlines.

3. **Save-design toast, Details PNG size, Pattern helper, Lucide notice, Offer, `/es`, overflow, trial mark, handoff (P2).** Await the Save-design gate. Make Details say 1024 (or download 512). Soften “guaranteed distinct.” Add an ISC notice to the pack README. Add a $3 Offer and fix the VideoObject date. Translate `/es`. Constrain 320/360. Stamp trial PNG/SVG inside the trim, or document that they are unstamped. Add a Brand Kit / BrandBar handoff, or stop pointing profile-colour errors at the Invoice Generator.

## Do not change without an owner decision

- Do not drop `/tool/logo-maker` or fold it into Brand Kit or Favicon Generator. See the C37 close table in the REPORT.
- Do not invent an AI generator or a built-in trademark search unless the owner asks.

## Already correct

- 41 searchable Lucide icons, monogram and pattern styles, four variants, local font outlining, SVG XSS escaping, transparent shape-none, PNG/SVG/ZIP cap-dialog at 0 with $3 / $9.99, honest trademark FAQ, local Save/Open design, no uploads, axe clean, Details/FAQ without the banned marketing word.

## Verification

Re-run scripts/px229.mjs: cafe search, XSS SVG, outlined font, shape-none alpha, all four gates at 0, no Save-design toast at 0, `/es`, 320/360/390. If remain ≥ 1 appears, take one official ZIP and a 1024 PNG, measure favicon/social pixels and the trial mark, re-click the same ZIP (must not take a second use), and stop. Do not long-hunt past five contexts. Do not quote video artwork that carries the banned marketing word.
