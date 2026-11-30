Sent: 2026-11-30 12:02 ET

# F9 (P2/P3): content, platform, accessibility and overlap

Generated 2026-11-30 12:02 ET · evidence: blog/*, video/*, matrix/*, a11y.json.

**Content.**
- No dedicated blog post: /blog/compress-powerpoint, how-to-reduce-powerpoint-file-size, compress-pptx and reduce-powerpoint-file-size all show "Post Not Found".
- The page links the guide "Finish a Deck for Sending: Fonts, Size and Notes". It is about "Presentation Studio" (now named Presentation Finisher on its tool page) and mentions Compress PowerPoint as the compress-only lane.
- No YouTube video: none among 992, although Compress PDF, Image, Video and Audio each have one.

**Platform.**
- iPhone SE overflows by 80 px (scrollWidth 400 on a 320 viewport), from the w-96 loading skeleton and a button. This is the same layout fix as #122.
- All other 9 devices are fine. Ads sit in their own slots without overlap (no ad change suggested).
- hreflang lists only en/es; hi/de/ja return 200 and /ar returns 404.
- The title "Compress a PowerPoint Online - Reduce .pptx Size" and the description are good. og:image is the default.

**Accessibility (axe).**
- With a deck loaded: 0 violations.
- On the page shell: label-content-name-mismatch (1), region (1), and color-contrast on Pixel 7 (`text-muted-foreground/50`).
- The three removal checkboxes are 24×24 px.

**Overlap, checked live.**
- **Presentation Finisher** (/tool/presentation-studio, Premium $3/$9.99) includes compression as one step. That is a fine ladder, if each page says so.
- **Compress PDF and Compress Image** are other formats: complementary, not duplicates. Their videos and pages could cross-link to this one.
- **No other PowerPoint compressor slugs** (pptx-compressor, powerpoint-compressor, compress-ppt, reduce-powerpoint-size, compress-word, compress-docx, image-compressor all show "Tool Not Found").
- **Shared code:** this tool uses the same pptxClean code as Clean PowerPoint (#122) for its optional removals.
