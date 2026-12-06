Sent: 2026-12-06 06:08 ET

Sent: 2026-12-06 06:06 ET

# #225 INSTRUCTIONS — Banner & Sign Maker

For Claude. Guest-facing Premium application at https://www.freedailypro.com/tool/banner-sign-maker (2 trial uses/day, $3 day pass, $9.99/month). Do not put the banned marketing word, or any offline-capability claim, in user-facing copy, video titles, captions or placeholders. Do not add the owner’s name to files. Do not place a print order. Cut briefs from docs/FIXES.md.

`printExport-Bmgx0nGg.js` is bit-identical to #214 (hash b0ac79296c9e83ebb050f65be0e26eb4f6474237e57dbfbe34c0d334fe982808). This page’s UI is `BannerSignMaker.tsx`. A ToolPage print-guard change also fixes other Premium tools.

## Must fix

1. **Ctrl+P at 0 (P1)** and **print-guard amount (P1).** Add a KeyP / beforeprint handler. Quote $3 on Premium applications and $1 on Professional tools.

2. **Walkthrough (P1).** Replace `j5Qcc08JSpA`. The live YouTube title, the title card and the preview caption use the banned marketing word (`video_title_has_free`; youtube/review-frames/s000.jpg and s050.jpg — do not quote them). The caption states 10 uses a day. State 2/day and $3 / $9.99, and show finished width, the DPI line, bleed and both download buttons.

3. **Number parsing (P2).** Use `strictNumber` / `readHint` on Width, Height and Finished width. Refuse `1e9`-style input. Cap pixel sides so a million-pixel canvas cannot be typed. When the visitor picks Yard Sign or Flyer (A4), set a matching finished width (24 in, 8.27 in or 210 mm).

4. **FAQ, blog, JSON-LD (P2).** Align Q4 and Q7 with the DPI line and Print PDF. Add $3 / $9.99 to the blog and a $3 Offer on SoftwareApplication.

5. **`/es`, overflow, axe, placeholder, trial badge (P2).** Translate the tool UI. Constrain 320/360 overflow. Name the colour swatches and label the footer field. Change the Add Point placeholder (BannerSignMaker.tsx line 260) so it does not use the banned marketing word. Lift the trial badge inside the trim, clear of the 0.125 in bleed.

## Do not change without an owner decision

- Do not drop `/tool/banner-sign-maker` or fold it into certificate-maker or invitation-card-maker. See the C36 table in the REPORT (and revisit against #226 brochure-flyer-maker).
- Do not invent a new price here.
- Tiling, crop marks, grommets and a vinyl-size preset list are product choices, not silent bugs. Details already disclose the one-column, no-wrap limit.

## Already correct

- Twelve presets, custom 2×6 ft at 150 DPI, exact Yard MediaBox / TrimBox / BleedBox, PNG at the typed pixel size, DPI line (once the width is right), 0.125 in bleed, local photo/logo, XSS as literal text, Download PNG / print PDF cap dialog at 0 with $3 / $9.99, Details honesty on raster PDFs and memory, privacy.

## Verification

Re-run scripts/px225.mjs: typo set + hints, Yard bleed boxes, Flyer A4 auto width, Ctrl+P at 0 (dialog plus a $3 guard sentence), `/es`, 320/360/390. If remain ≥ 1 appears, take one official PNG or print PDF, confirm the trial badge sits inside the trim, re-click the same file (must not take a second use), and stop. Do not long-hunt past five contexts. Do not quote video artwork that carries the banned marketing word.
