Sent: 2026-11-30 13:29 ET

# F8 (P2/P3): content, platform, accessibility, duplicates

Generated 2026-11-30 13:29 ET.

**Content and SEO**
- **Blog:** /blog/images-to-powerpoint and /blog/photos-to-powerpoint → "Post Not Found".
- **YouTube:** no video among 992 channel items (lists from today's #123 fetch). Image to PDF and Photo Collage Maker have one.
- **SEO:** title "Images to PowerPoint Online - One Picture per Slide", good description, canonical, 3 JSON-LD blocks. og:image is the default. hreflang lists en/es only, yet /de, /hi and /ja return 200 and /ar returns 404.
- **The guide:** clear and mostly right (types, Fit vs Fill, order, sizes, alt text, GIF animation, 100 cap). It says nothing about photo location (F1). "Sideways photos are turned upright" is wrong for WebP (F2). "Wider than 2560" should be "longer side" (F4).

**Platform and accessibility**
- iPhone SE (320 px) overflows to 329 because of a button; ja desktop overflows; other devices are OK.
- axe on the page: label-content-name-mismatch (1, serious) and region (1). axe on the loaded editor (main): 0 violations.
- The caption checkbox is 24×24 px on iPhone 13. Keyboard users need 27 Tabs to reach the drop zone. Arrows and remove have per-file aria-labels (good).

**Duplicates and overlap**
- **Photo Slideshow Maker** (Premium, PowerPoint & Slides, $3/$9.99) turns photos into a self-running .pptx with transitions and timing. It is the closest overlap: the same input and output, at a higher tier. It's a ladder if both pages say so; today neither links to the other (Q3).
- **Image to PDF:** the same pictures, as a PDF. The guide already points there.
- **Photo Collage Maker:** many pictures on one page, which is different.
- **Markdown to PowerPoint, Presentation Maker and AI Presentation Maker:** share the pptxgenjs builder (text decks).
- **PowerPoint to Images:** the reverse.
- **PowerPoint's own Photo Album** (Insert → Photo Album): has 1/2/4 per slide, frames and captions, which this tool lacks. But PowerPoint for the web and Mac don't have it, so the tool is still useful.
- **Not a duplicate.**
