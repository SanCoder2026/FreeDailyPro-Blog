Sent: 2026-12-06 06:19 ET

Sent: 2026-12-06 06:18 ET

# #226 INSTRUCTIONS — Brochure & Flyer Maker

For Claude. Guest-facing Premium application at https://www.freedailypro.com/tool/brochure-flyer-maker (2 trial uses/day, $3 day pass, $9.99/month). Do not put the banned marketing word, or any offline-capability claim, in user-facing copy, video titles, captions or placeholders. Do not add the owner’s name to files. Do not place a print order. Cut briefs from docs/FIXES.md.

`printExport-Bmgx0nGg.js` and `BrandBar-CqBQs4X6.js` are bit-identical to #225. `useProject-Bwvw8Ko7.js` is bit-identical to #224. This page’s UI is `BrochureFlyerMaker.tsx` and `flyerArtboard.ts`. A ToolPage print-guard change also fixes other Premium tools.

## Must fix

1. **Ctrl+P at 0 (P1)** and **print-guard amount (P1).** Add a KeyP / beforeprint handler. Quote $3 on Premium applications and $1 on Professional tools.

2. **Walkthrough (P1).** Replace `xQdq45H9Vnc`. The live YouTube title, the title card and the end cards use the banned marketing word (`video_title_has_free`; youtube/review-frames/s001.jpg and the contact sheet — do not quote them). A caption states 10 uses a day. State 2/day and $3 / $9.99, and show paper sizes, trim/safe guides and print-shop bleed.

3. **Copy and toast (P2).** Rewrite the blog export section and How-to so they match the four buttons (full-page PDF, no 0.5 in margin, no 2–24 in finished-width field). Add 2/day and $3 / $9.99, and a $3 Offer on SoftwareApplication. Await the download gate and do not toast success when the cap dialog blocked the save. Use a single inch size so A4/A5 PNG height is exactly `round(hIn×300)`.

4. **`/es`, overflow, trial badge (P2).** Translate the tool UI. Constrain 320/360 overflow. Lift the trial badge inside the trim, clear of the 0.125 in bleed.

## Do not change without an owner decision

- Do not drop `/tool/brochure-flyer-maker` or fold it into banner-sign-maker or certificate-maker. See the C36 close table in the REPORT.
- Do not invent a new price here.
- Bi-fold / tri-fold / fold marks are product choices, not silent bugs. Details already disclose the one-page layout. Whether the name should keep “Brochure” is an owner question.

## Already correct

- Letter / A4 / A5 / half-letter selectors, Letter MediaBox / TrimBox / BleedBox, near-ISO A4 exact PDF (not the #225 8.27 in issue), 300 DPI Letter PNG, trim/safe guides, overflow alert, headline auto-fit, local photo/logo, XSS as literal text, all four export buttons cap-dialog at 0 with $3 / $9.99, privacy, named colour swatches, axe clean.

## Verification

Re-run scripts/px226.mjs (and the follow-up if a device still has remain 0): A4 exact boxes, Letter bleed boxes, all four gates at 0 (wait for the PDF render), Ctrl+P at 0 (dialog plus a $3 guard sentence), no success toast at 0, `/es`, 320/360/390. If remain ≥ 1 appears, take one official image or PDF, confirm the trial badge sits inside the trim, re-click the same file (must not take a second use), and stop. Do not long-hunt past five contexts. Do not quote video artwork that carries the banned marketing word.
