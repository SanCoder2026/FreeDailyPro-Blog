Sent: 2026-11-30 07:53 ET

# F6 (P2): links, layout, RTL, phones, accessibility

- **Links (R01, X01):**
  - Run hyperlinks (https, mailto) and shape click actions: text kept, link gone.
  - Plain URL text: not linked.
  - Not listed under "Not carried over".
  - Linked pictures: dropped silently.
- **Layout:**
  - On picture-heavy slides the pictures overflow and are clipped at the bottom (R01 s3: second picture cut; P01 s2: third picture cut).
  - `fit()` shrinks the text to calc(3.1cqw×0.16) = 0.5cqw (unreadable "White text on white" line on P01 s2).
- **Reading order** is z-order (R01 s1).
- **RTL:** `<html lang="en">`, no `dir`; Arabic and Hebrew are left-aligned with an LTR base (W01 s3).
- **CJK:** renders.
- **Phones:**
  - The slide frame is 366×206 on iPhone 13, 388×218 on Pixel 7 and 296×167 on iPhone SE, with body text about 9–11 CSS px. There is no reflow.
  - Tap zones and swipe work.
- **Accessibility (axe, output):**
  - label-content-name-mismatch (Back / "Previous slide") on every file.
  - `list` on decks with indented bullets (`<ul><li>…</li><ul>`).
  - No h1.
  - The grid dialog does not take focus.
  - Exact look has no headings.
- **Large decks:** pictures are embedded at their original size (B01: 12 photos = 2.69 MB; B03: 38.7 MB after dropping 39 pictures).
