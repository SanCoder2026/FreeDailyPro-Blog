Sent: 2026-11-30 08:59 ET

# F5 (P1) Safari/iPhone (WebKit): slides come out white or lose pictures and charts

Generated 2026-11-30 08:59 ET.

Recheck of #117 F5 in the video tool. Playwright WebKit (desktop) and iPhone 13 emulation, compared frame by frame with Chromium (analysis/engine-diff.json, analysis/wk-vs-ff-frames.jpg):

| Deck | WebKit / iPhone result |
|---|---|
| G07 12 photos | Slides 1–2 **completely white** for their whole time (98.6% / 87% of pixels differ); slides 3–12 equal |
| G02 media | Slide 3 chart and slide 4 pie chart **missing** (15% differ); photo and gradient present this time (in #117 the photo and gradient were the ones missing) |
| P01 | Slide 2 pictures missing (black placeholder only); hidden pink picture on slide 1 missing |
| S03 text, G08 colours | Equal (1–3% anti-aliasing) |

Firefox and Pixel 7 match Chromium (≤1.4%). Which pictures drop changes between decks and runs, so it looks like a load/decode race in the renderer (pictures drawn before they finish loading). Same result in two separate WebKit runs today (eng-wk, eng-iphone). Needs a check on a real iPhone and Mac Safari (rerun row).

Why P1: an iPhone user gets a video whose first slides are blank, with no error, and may post it.
