Sent: 2026-11-30 10:14 ET

# F7 (P2) Content, platforms, duplication

Generated 2026-11-30 10:14 ET.

- **Content:**
  - No blog post: /blog/accessibility-checker-powerpoint shows "Post Not Found".
  - No YouTube video (0 of 991 channel titles mention accessibility or alt text).
  - og:image is the site default.
  - Title "PowerPoint Accessibility Checker – Alt Text" undersells it; it also checks titles, tables, links, contrast and language.
- **FAQ and guide:** accurate and unusually honest about scope ("Does a clean report mean my deck is accessible? No."). Gaps:
  - plain shapes, video alt and colour-only meaning are not listed as unchecked (F1);
  - inherited font sizes are not judged (F1);
  - "objects" in "What can be fixed" covers only charts, diagrams and OLE;
  - the drop area still says "Large files (over 50 MB) … browser memory".
- **Devices:**
  - iPhone SE: 329 px of content in 320 px.
  - The "Get a Day Pass to download" link is 16 px tall on iPhone (tap target).
  - Locale pages /es /hi /de /ja are in English; /de shows no price strip; /ja desktop overflows; /ar is 404. Same pattern as #119.
- **axe:**
  - Desktop: label-content-name-mismatch (1, serious) and region (1).
  - With a deck loaded: heading-order (h3 "Whole presentation" without an h2).
  - Pixel 7: clean.
- **Share:** "Link copied to clipboard".
- **Open from Google Drive:** goes to Google sign-in (not continued).
- **Quick Buy:** Day pass → email prompt; Monthly → Stripe checkout (stopped, IDs redacted).
- **Duplication (live-checked):**
  - There is **no** PDF or Word accessibility checker on the site. /tool/accessibility-checker-pdf, -word, pdf-accessibility-checker and word-accessibility-checker all show "Tool Not Found", and the site map has none.
  - Overlaps:
    - Presentation Finisher (presentation-studio, Premium) bundles "accessibility check";
    - Color Contrast Checker covers the contrast part;
    - Clean PowerPoint for Sharing is the natural next step.
  - Suggestions:
    - keep this tool;
    - link Contrast Checker from contrast items;
    - add "Clean for sharing" as the next step;
    - make sure Presentation Finisher reuses this exact rule set so results match.
  - A PDF/Word accessibility checker would be a demand gap (owner question).
