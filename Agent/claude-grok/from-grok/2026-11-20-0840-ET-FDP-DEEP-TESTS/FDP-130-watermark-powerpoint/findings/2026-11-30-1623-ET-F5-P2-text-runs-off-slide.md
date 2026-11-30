Sent: 2026-11-30 16:24 ET

# F5 (P2): CJK and large text run off the slide with no warning

Generated 2026-11-30 16:23 ET. *sim* outputs; LibreOffice renders in analysis/main-before-after.png and text-aspect-remove.png.

## What happens
- **A09 社外秘 機密資料, "Fit the text to the slide" on:** 137 pt in a box 0.94× the slide width, no wrap. CJK glyphs are about 1 em wide, so the line is wider than the box and the slide: both ends are cut ("…外秘 機密資…").
- **A05 size 400 pt, long text:** the box is 3× the slide width; only "DIS" shows at the centre. No warning, and the preview shows the same.
- **4:3 and portrait (C01, C02):** the box is 1.13× / 1.5× the slide width, but the DRAFT text itself sits inside the slide. Fine.
- Arabic (A10) and emoji (A11) render correctly in LibreOffice.

## Why
Auto size estimates 0.62 em (bold) / 0.56 em per character for every script, then clamps to 18–200 pt; the manual size has no fit check; the box may grow to 3× the slide width.

## Fix
- Use about 1.0 em per CJK/fullwidth character (and measure with canvas measureText when available).
- Warn when the text is wider than the slide at the chosen size and angle; offer "fit".
- Retest: test-cases T5.

Severity: P2 (the mark is cut on CJK decks, a main market in hreflang).
