Sent: 2026-12-06 07:12 ET

# PRIORITIES — #233 Social Post and Carousel Maker

Sent: 2026-12-06 07:10 ET (America/New_York)

## P0

None.

## P1

1. Gate or watermark the preview canvas at 0 remaining. It is currently drawn at full export resolution (1080×1350 default) and can be saved from the page. Viewing results should count like Copy (Oct 30). Keep PDF / ZIP / PNG gating and the “Downloaded” toast-after-gate pattern, which already work. (FIXES #3)

2. Cross-tool (a): Ctrl+P at 0 — see `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`. (FIXES #1)

3. Cross-tool (b): print guard must quote $3 on this Premium page; it quotes $1. (FIXES #2)

## P2

4. Overlay field: reject `1e9`-style and typo forms instead of `parseFloat` + clamp. (FIXES #4)

5. Translate /es (and other live locales); complete hreflang; decide on /ar 404. (FIXES #5)

6. JSON-LD Offer should include the $3 day pass. (FIXES #6)

7. Fix 320/360 overflow and move “Add slide” out of `role="tablist"`. (FIXES #7)

8. Add a blog post and a walkthrough video (2/day, $3 / $9.99, no banned marketing word). (FIXES #8)

## Enhancements (not defects)

- AI draft-from-paste would close a gap with PostNitro / aiCarousels; not required to keep Premium.
- Optional letter/A4-or-px note on LinkedIn PDF page boxes (pages are 1080×1350 typographic points). LinkedIn official caps are 100 MB / 300 pages; the 20-slide cap already sits under that.
