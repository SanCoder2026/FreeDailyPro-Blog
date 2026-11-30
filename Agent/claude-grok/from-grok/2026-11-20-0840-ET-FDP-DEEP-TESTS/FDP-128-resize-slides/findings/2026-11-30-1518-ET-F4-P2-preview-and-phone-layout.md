Sent: 2026-11-30 15:19 ET

# F4 (P2): the preview shows hidden shapes; the page widens on phones once a deck is loaded

Generated 2026-11-30 15:18 ET.

**The preview shows hidden content (shared slide previewer)**
- In the Before and After previews, a shape marked hidden (hidden="1", SECRET-HIDDEN-SHAPE-128) is drawn as if visible (shots/B01-R02-43-fit.jpg).
- The hidden slide (SECRET-HIDDEN-SLIDE-128) appears in the thumbnail strip, labelled only in the count ("3 slides (1 hidden)").
- The file itself keeps both hidden, so this is on-screen only. It still exposes hidden content during screen sharing, and it misleads the "check the preview" advice: what you see is not what the slide show shows.
- **Fix:**
  - skip hidden="1" shapes in the renderer;
  - mark hidden slides in the strip (dimmed, with a "Hidden" badge).

**Phone layout after loading a deck**
- In iPhone 13 and iPhone SE emulation, once R01 is loaded and resized to 4:3, the layout viewport grows to **1096 CSS px** (innerWidth 1096). The After image and the 8-thumbnail strip don't wrap or scroll, so the whole page zooms out (cases/iPhone13-loaded.jpg).
- Before a file is loaded:
  - iPhone SE (real WebKit) still overflows 329/320 (the button row);
  - ja desktop is 1369/1366.
- **Taps are intercepted:** in the iPhone 13 run with R01, a normal tap on the "Fit" button was blocked twice: the header's "Only .pptx files stay entirely in your browser…" paragraph lay over it (Playwright: "runtime-detail … intercepts pointer events"). The run needed dispatched clicks (DISPATCH=1). A real phone user may tap and get nothing.
- **Fix:** give the before/after grid columns `min-w-0`, make the thumbnail strip `overflow-x-auto`, and size the After image by width.

**Other accessibility items (P3)**
- After a resize, axe finds:
  - aria-allowed-role ×8 (`button role="listitem"` in the strip);
  - heading-order (the h3 "Before" under h1).
- The matrix finds:
  - color-contrast (serious, ×1, `.text-muted-foreground/50`);
  - label-content-name-mismatch ×1;
  - region ×1.
- On phones:
  - every size and mode button is 32 px tall;
  - "Get a Day Pass to download" is 16 px;
  - the "Scale text" checkbox is 24 px.
- It takes 27 Tab presses to reach the drop zone.
- The mode explanations ("everything stays on the slide", "edges may be cut off") exist only as `title` tooltips, so phone and keyboard users never see them.
