Sent: 2026-12-06 04:38 ET

Sent: 2026-12-06 04:37 ET (America/New_York)

# FDP-215 priorities — Meme Generator

## P0

None confirmed.

## P1

1. **Ctrl+P at 0 remaining is not capped**, and the shared ToolPage print-guard quotes **$1**, not this tier’s **$3**. Confirmed with a Playwright print-media PDF whose only extractable text is: “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.” Download Meme already caps correctly with $3 / $9.99. This is a defect, not an owner question.
2. **YouTube title and description.** `iWPx1v6eR_Y` is flagged in tools.csv (`video_title_has_free` = y). The published description talks about daily uses with no account and never states 2 uses/day or $3 / $9.99. Exact wording is in `cites/youtube-iWPx1v6eR_Y-description.txt`.

## P2

3. The tool’s own blog (`/blog/meme-generator`) is accurate about the product limits but omits the Premium 2 uses/day pool and the $3 / $9.99 prices. JSON-LD Offer is $9.99/month only.
4. tools.csv lists output types `JPG;PNG` and mentions `share;save`. Live export is PNG only; there is no Save control.
5. Mobile: 37 px overflow at 320 (the canvas and Feedback) and 17 px at 360; 390 clean. axe 390: one color-contrast violation.
6. `/es` and `/fr` keep an English H1 and English UI. (`/ar` 404 is expected — not in hreflang.)
7. Hidden `https://www.freedailypro.com/tool/meme-video-generator` still returns 404 instead of a 301 to add-text-to-video (already noted in DUPLICATES.md).
8. No HEIC, large-file, or low-res warning on upload. GIF-as-still is already disclosed.
9. Completeness enhancements (not defects of the current FAQ): licensed template set, drag-resize text, aspect presets, JPG/GIF/WebP, Copy / Web Share of the meme. If templates are added, review licensing; do not ship well-known stills without a rights decision (owner question at that time).
10. Owner question (not a code defect): does a two-line still captioner with no template library belong on the Premium $3 / $9.99 tier, or would Professional fit better?

## Do not raise

- Download after the canvas is already on screen, in a visit that has already taken a use, is unmetered and intended.
- There is no font-size field; do not fail typo tests until one is added.
- Absence of bundled meme stills is not a copyright defect.
- Floating “no AI caption” is not a bug; none is claimed.
- Photo privacy is intact; Google Fonts is disclosed.
