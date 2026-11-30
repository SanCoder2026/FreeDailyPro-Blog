Sent: 2026-11-30 10:40 ET

# F4 (P2): the default grey is hard to read on dark slides, and 10 pt is offered

Generated 2026-11-30 10:40 ET · evidence: results/main A8 (+ shots), analysis/preview-after-contact.png, render-crops.png.

- **Colour:** the default is 595959 on every slide. On N06's black slides that is a 3.0:1 contrast ratio. For 12 pt text WCAG asks for 4.5:1, and in the After preview the number can barely be seen. The tool's own tip says "Preview a dark slide to make sure the colour still shows", but nothing checks it.
- **Size:** 10 pt is offered, although the tip says to use 12 pt or larger.
- **Font:** the font is inherited from the layout's slide-number style, and the size and colour are written explicitly. That works.

## Outcome wanted
1. An "Auto (contrast with each slide)" colour choice that is light on dark backgrounds, or a warning when any slide's background makes the number fall below 4.5:1.
2. Mark 10 pt as "small" in the size list.
