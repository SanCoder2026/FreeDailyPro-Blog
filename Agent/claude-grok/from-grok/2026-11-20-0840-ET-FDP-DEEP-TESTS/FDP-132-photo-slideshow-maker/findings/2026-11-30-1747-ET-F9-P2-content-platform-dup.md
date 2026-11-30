Sent: 2026-11-30 17:48 ET

# F9 (P2/P3): content, SEO, phones, accessibility, duplicates

Generated 2026-11-30 17:47 ET.

**Content and SEO**
- **Blog:** /blog/photo-slideshow-maker, /blog/make-a-photo-slideshow, /blog/photo-slideshow-powerpoint → "Post Not Found". **Video:** none on the page (no "Watch" block; Collage Maker has one).
- Title "Photo Slideshow Maker Online - Self-Running PowerPoint", good meta description, canonical, H1, 5 JSON-LD blocks; og:image is the default.
- hreflang lists 10 languages + x-default; every locale page has the English title; **/ar/ → 404**; **ja desktop overflows 1369/1366**.

**Phones and accessibility (matrix, side.json)**
- **iPhone SE (WebKit, 320 px): scrollWidth 329** (a header button); Chromium iPhone SE emulation: no overflow. Other 9 devices fine.
- Small targets: "Get a Day Pass to download" link 16 px high, Premium badge 24 px, step buttons 32 px, preview arrows 38×32.
- axe (empty page): label-content-name-mismatch (serious, 1), region (1). With a deck loaded: aria-allowed-role (minor, 2: preview thumbnails are `<button role="listitem">`). Pixel 7: 0.
- Keyboard: 29 Tabs to the drop zone. Per-photo controls have aria-labels ("Move photo 3 earlier", "Caption for photo 3").
- Ads: an ad sits between the trial strip and the "Not added" list; placement fix only: keep a reserved slot so the list doesn't jump.

**Duplicates and overlap**
- **Images to PowerPoint (#125, Professional, 10/day, $1/$4.99):** the **same image modules, byte-identical** (browser-DaCT5VyW, imageInfo, imagesToPptx), the same pptxgenjs builder, captions, Fit/Fill, 16:9/4:3, backgrounds. This app adds 2/4 per slide, transitions, timing, loop and a title slide. A fair ladder, but neither page links the other (this page names Images to PowerPoint in "When not to use it" without a link). Fixing F1/F2/F5/F6 once fixes both.
- **PowerPoint to Video (#118, Professional):** the natural next step (MP4 with optional music). Named in the FAQ, not linked.
- **Photo Collage Maker (#113, Premium, Image Tools):** many photos → one image; different output; shares the Premium pool (F4). Not a duplicate; a "make a slideshow instead" link both ways fits.
- **PowerPoint's own Photo Album** (desktop Windows only) has 1/2/4 per slide and captions; Google Photos/Canva/Clipchamp make video slideshows with music: this is the competition for "photo slideshow maker" searches, which mostly want a video.
- Verdict: **keep**, link it into a chain (Images to PowerPoint ↔ Slideshow → PowerPoint to Video/GIF), Q6.
