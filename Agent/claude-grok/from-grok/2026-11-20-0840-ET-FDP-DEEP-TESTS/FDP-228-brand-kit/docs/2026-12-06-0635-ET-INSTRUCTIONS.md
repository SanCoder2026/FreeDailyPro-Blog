Sent: 2026-12-06 06:36 ET

Sent: 2026-12-06 06:35 ET

# #228 INSTRUCTIONS — Brand Kit Maker

For Claude. Guest-facing application at https://www.freedailypro.com/tool/brand-kit. Live tier is Premium (2 trial uses/day, $3 day pass, $9.99/month) — verify again if the owner changes the plan. Do not put the banned marketing word, or any offline-capability claim, in user-facing copy, video titles, captions, PDF text or placeholders. Do not add the owner’s name to files. Cut briefs from docs/FIXES.md.

`useExportGate-DHT3Xr26.js` is bit-identical to #227. BrandBar-CqBQs4X6.js on the design makers is bit-identical to #225–#227 and reads `sessionStorage['fdp-brand-tokens-v1']`. Colour maths live in `brandColor.ts`. Cross-tool items (a) and (b) are in `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`. For this live Premium page the print-guard should quote $3.

## Must fix

1. **Cross-tool (a) and (b) (P1).** See the consolidated list. Evidence: evidence/playwright-print-at0.pdf sha256 20d20e0e4cb63b14d9e26acebc19843acdbb647688ce75d4a65adf517eba36bc and analysis/print-guard-snippet.txt.

2. **Banned marketing word (P1).** Details Limitations and the brand-sheet PDF fonts line (`details_limitations_has_free`, `pdf_fonts_line_has_free`). Cite cites/details-flags.json and src/brandKit.ts:105; do not quote the sentences. Say “open-licence Google Fonts” (the FAQ already does).

3. **Walkthrough (P1).** Recut `iOTJYv1ZEY8` (or its description) so it states 2/day and $3 / $9.99, not 10 trial usages every day. Title is already clean (`video_title_has_free` is false).

4. **Colour typo, profile toast, Offer, `/es`, overflow, label, FAQ Q3, trial mark (P2).** Reject `1e9` as a colour; await the Save-profile gate; add a $3 Offer; translate `/es`; constrain 320/360; label `bk-color`; make FAQ Q3 match Q8; stamp the brand-sheet PDF inside the trim (or document that the ZIP is unstamped).

## Do not change without an owner decision

- Do not move this page to a Workflow price, or fold it into Brand Studio, without an explicit decision. Live evidence is Premium. See the C37 table in the REPORT.
- Do not invent CMYK, favicon packs, social sizes or a logo generator unless the owner asks. Details already disclose the limits.
- Do not drop `/tool/brand-kit` or merge it into colour-palette or contrast-checker.

## Already correct

- Local logo colour pick, HEX swatches, WCAG math (same as #220), five font moods, ZIP extras, BrandBar same-tab apply, JSON round-trip, ZIP / Save brand file / Back up cap-dialog at 0 with $3 / $9.99, privacy copy (tab-scoped, no upload), ladder CTA to Brand Studio.

## Verification

Re-run scripts/px228.mjs and scripts/px228-brandbar.mjs: typo set (especially `1e9`), all four gates at 0, no Save-profile toast at 0, BrandBar on the menu maker in the same tab, `/es`, 320/360/390. If remain ≥ 1 appears, take one official ZIP, inspect the brand-sheet PDF, re-click the same file (must not take a second use), and stop. Do not long-hunt past five contexts. Do not quote Limitations or PDF sentences that carry the banned marketing word.
