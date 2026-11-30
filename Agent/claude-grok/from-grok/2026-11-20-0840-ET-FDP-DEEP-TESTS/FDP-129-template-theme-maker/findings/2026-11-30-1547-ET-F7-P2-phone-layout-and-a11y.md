Sent: 2026-11-30 15:47 ET

# F7 (P2/P3): phone layout and accessibility

Generated 2026-11-30 15:47 ET.

## Phones
- **iPhone 13 (390 px, Chromium emulation).** After a deck is loaded, the page zooms out to a 552 px layout viewport. The before/after previews and the thumbnail strip are wider than the screen, so everything else sits in the left 390 px with a blank band on the right (live/cases/iPhone13-loaded, side.json overflow-iPhone 13 vw 552). This is the same shared preview component as Resize (#128 F4), with a smaller effect here.
- **iPhone SE (320 px, real WebKit, empty page).** scrollWidth 329: a header button overflows (matrix devices).
- **ja locale (desktop).** Horizontal overflow (matrix locales).
- **Tap targets (iPhone 13 / SE).** Hex boxes are 96×32 px, colour pickers 40×36 px, name/font fields 36 px high: below 44 px. The twelve colour rows make a long page (about 6,200 CSS px on iPhone 13).
- Taps worked. No click interception (DISPATCH was not needed).

## axe
- **Loaded:**
  - aria-allowed-role: the thumbnail buttons use role="listitem" (4);
  - heading-order: an h3 "Before" with no h2 above it.
- **Matrix (Desktop):** label-content-name-mismatch (serious, 1), region (1).
- **Matrix (Pixel 7):** color-contrast (serious, 2). Both are the site's own muted label text under the reserved ad slots (placement/label fix only; no change to the ads).
- **Empty page:** 0 violations (side.json axeEmpty).
- **Labels.** Colour pickers are labelled ("Pick Accent 1"); hex boxes have labels; the slide-choice groups use aria-pressed. The status line is role=status (good).
- **Keyboard.** 27 Tabs from the top to the drop zone (past both Quick Buy buttons).

## Fix
- Constrain the previews and strip to the container (min-w-0, max-w-full, overflow-x-auto on the strip).
- Make the hex/picker targets 44 px on touch.
- Collapse "Theme colours" into two rows (text/background, accents/links) with a "show all" control on phones.
- Use role="list"/"listitem" on wrappers, not on buttons; make "Before"/"After" h2 or plain text.
- Raise the slot label contrast.
