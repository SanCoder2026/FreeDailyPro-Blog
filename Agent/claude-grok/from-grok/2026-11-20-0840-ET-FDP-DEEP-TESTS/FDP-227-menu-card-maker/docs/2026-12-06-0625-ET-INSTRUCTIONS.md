Sent: 2026-12-06 06:26 ET

Sent: 2026-12-06 06:25 ET

# #227 INSTRUCTIONS — Menu Maker

For Claude. Guest-facing Premium application at https://www.freedailypro.com/tool/menu-card-maker (2 trial uses/day, $3 day pass, $9.99/month). Do not put the banned marketing word, or any offline-capability claim, in user-facing copy, video titles, captions or placeholders. Do not add the owner’s name to files. Cut briefs from docs/FIXES.md.

`printExport-Bmgx0nGg.js` and `BrandBar-CqBQs4X6.js` are bit-identical to #226. `useExportGate-DHT3Xr26.js` is bit-identical to #223. This page’s UI is `MenuCardMaker.tsx` and `PrintShopPdfButton.tsx`. Cross-tool items (a) and (b) are in `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`.

## Must fix

1. **Cross-tool (a) and (b) (P1).** See the consolidated list. Evidence on this page: evidence/playwright-print-at0.pdf sha256 91bac2abcf341ef6bd70b492f9add829decc3f9b140d7bae304d0c823047e82e and analysis/print-guard-snippet.txt.

2. **Walkthrough (P1).** Replace `a5lyb_NP-QQ`. The live YouTube title, the title card and the end cards use the banned marketing word (`video_title_has_free`; youtube/review-frames/s001.jpg and the contact sheet — do not quote them). A caption states 10 uses a day. State 2/day and $3 / $9.99, and show print-shop width, page breaks and the dollar-sign trap.

3. **Toast and typo hints (P2).** Await the download gate on Image and Letter PDF (Print-shop already uses `checkExport()`). Do not toast success when the cap dialog blocked the save. Hint or refuse `1e9`-style and locale price strings; hint when finished width `10-20` is read as 10. Add a $3 Offer on SoftwareApplication.

4. **`/es`, overflow, axe, trial badge (P2).** Translate the tool UI. Constrain 320/360 overflow. Name the trash buttons, label the name and colour fields, and give the logo thumb an alt. Lift the trial badge inside the trim, clear of the 0.125 in bleed.

## Do not change without an owner decision

- Do not drop `/tool/menu-card-maker` or fold it into brochure-flyer-maker. See the C36 table in the REPORT.
- Do not invent a new price here.
- Currency symbols, allergen icons, a QR slot, paper-size presets, folds and dot leaders are product choices. Details already disclose the limits. A currency-symbol control is an owner question.

## Already correct

- Six typographic themes, 1- or 2-column layout, page-break checkbox for Print / Save as PDF, Letter 612×792 image-PDF with a 0.5 in margin, print-shop 5.5 in bleed boxes, 300 DPI-at-8.5 in PNG, local photos, XSS as literal text, all four export buttons cap-dialog at 0 with $3 / $9.99, blog and Details honesty (including Google Fonts and the dollar trap).

## Verification

Re-run scripts/px227.mjs: Letter and 5.5 in bleed boxes, typo set on price and finished width, all four gates at 0 (wait for the Letter render), no success toast at 0, `/es`, 320/360/390. If remain ≥ 1 appears, take one official image or PDF, confirm the trial badge sits inside the trim, re-click the same file (must not take a second use), and stop. Do not long-hunt past five contexts. Do not quote video artwork that carries the banned marketing word.
