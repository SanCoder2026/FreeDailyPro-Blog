Sent: 2026-11-30 15:19 ET

# F2 (P2): Fit and Fill stretch full-slide pictures out of proportion

Generated 2026-11-30 15:18 ET.

**What happens**
- The code treats any shape covering at least 98% of the slide as "full-slide" and stretches it to the new page in Fit and Fill mode (`stretchFull`). That includes **pictures**.
- So a full-bleed photo changes its aspect ratio:
  - 16:9 → 4:3: 1.778 → 1.333 (A01, A02);
  - → 16:10: 1.6;
  - → A4: 1.414;
  - → Letter: 1.294;
  - → A4 portrait: **0.707** (A08);
  - → 1080×1080: 1.0;
  - → 1080×1920: 0.562;
  - 4:3 → 16:9: 1.333 → 1.778 (B05, B06).
- The round circle in the test picture renders as an ellipse (content-before-after.jpg, row 2 slide 6; row 3 last image).

**Contradiction:** the page says "Fit keeps every proportion" and "Fill keeps proportions". Only Stretch is supposed to squash pictures.

**Related**
- Slide backgrounds with a stretched picture (`<p:bg>` blipFill stretch) are always distorted when the page shape changes. PowerPoint does the same, but the page could say so.
- Tiled backgrounds stay tiled (PASS).

**Fix**
- For full-slide `p:pic`, keep the ratio:
  - in Fill: cover the page and crop with srcRect;
  - in Fit: contain it and centre.
- Stretch only non-picture shapes (rectangles and bars).
- Mention stretched background pictures in the result.
