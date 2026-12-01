Sent: 2026-11-30 21:39 ET

# F1 · P1 · On small phones the Delete button is outside its card and can't be tapped; the page widens after making

Generated 2026-11-30 21:38 ET. Script: scripts/px139-mobile.js (O1 loaded, then tap "Delete slide 3"). Screenshots: evidence/cases/mobile-*.jpg, iphone-se-loaded.jpg, iPhone13-loaded.jpg.

| device (engine) | viewport | card 3 x-range | bin x-range | tap "Delete slide 3" |
|---|---|---|---|---|
| iPhone SE (WebKit) | 320 | 16–154 | **155–199** | **blocked** (another element receives the tap) |
| Galaxy S9+ (Chromium) | 320 | 16–154 | **155–199** | **blocked** |
| iPhone 13 (WebKit) | 390 | 16–189 | 155–199 | works ("7 slides in the new file · 1 deleted") |
| Pixel 7 (Chromium) | 412 | 16–200 | 155–199 | works |

- Each card has 4 icon buttons (earlier, later, copy, bin) in a row that doesn't wrap. Below roughly 360 px, the 2-column grid makes the card narrower than the row, so the bin is pushed under the next card. The screenshot shows only 3 icons per card.
- The page's own tip says "Use the keyboard arrows on the buttons when dragging is awkward on a phone". Moving works there, but deleting, the tool's main action, does not.
- **After "Make new presentation" on iPhone 13**, the document becomes 961 px wide (side.json overflow-iPhone 13: vw 961). The whole page is zoomed out, with the preview/grid pushing it wider. Screenshot: iPhone13-loaded.
- Before any file is loaded, iPhone SE already overflows 329/320 (a full-width button; cross-tool known issue).

## Fix
- Use 1 column below 400 px, or wrap the icon row (2×2), or put the bin in a menu.
- Constrain the After preview strip to the viewport (overflow-x: auto inside its own box).
- Test at 320 and 360 px.
