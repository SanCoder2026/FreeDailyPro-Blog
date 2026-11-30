Sent: 2026-11-30 07:53 ET

# F1 (P0): hidden objects, off-slide text, crops, covered pictures and photo metadata are published

**Deck:** testfiles/P01-privacy.pptx (scripts/make116.py). LibreOffice shows none of these items (analysis/ref/P01-privacy.pdf).

| Item in the deck | Text mode (P01, E04 in all engines) | Exact look (K01, clean settings) |
|---|---|---|
| Text box hidden in the Selection Pane ("SECRET-HIDDEN-SHAPE") | Shown as a paragraph | In `alt` and screen-reader text |
| Hidden group ("SECRET-HIDDEN-GROUP") | Shown | In `alt` and screen-reader text |
| Hidden picture ("SECRET-HIDDEN-PIC") | Shown | Not drawn |
| Text placed off the slide ("SECRET-OFFSLIDE") | Shown | In `alt` and screen-reader text |
| Picture cropped to its left half | Full picture, with "SECRET-CROPPED / ACCT 1234-5678" visible | Cropped correctly |
| Picture covered by a black rectangle | Shown in the clear ("SECRET-UNDER-SHAPE") | Covered correctly |
| JPEG with EXIF GPS, Model, Artist and ImageDescription | Original bytes embedded: GPS 40°44'55.74"N 73°59'7.54"W, Artist SECRET-EXIF-ARTIST, Model SECRET-EXIF-MODEL | Re-encoded, no EXIF |
| White text on white | Shown, in the theme colour | Invisible, but in `alt` |

**Not leaked:** speaker notes (only when ticked), the hidden slide (only when ticked), comments (legacy comment1.xml and its author), and document properties (author, title, subject, keywords, comments, last modified by, category).

**Root cause (PowerPointToHtml / SlideUi):**
- `Z()` walks every `sp` and `grpSp` in `spTree` and never reads `cNvPr@hidden` or `a:off`.
- `Ie()` regex-matches every `<p:pic>`, ignores `hidden` and `srcRect`, and embeds `e.file(path)` bytes unchanged.
- Exact look builds `alt` and `.sr` from the same paragraph list.

**Evidence:**
- live/main/dom/P01-privacy-text.html, live/fix/dom/K01-P01-exact-clean.html.
- analysis/shots/P01-text-s1.png and P01-text-s2.png.
- The exiftool output is in REPRODUCE.

**Fix:** see PRIORITIES #1.
