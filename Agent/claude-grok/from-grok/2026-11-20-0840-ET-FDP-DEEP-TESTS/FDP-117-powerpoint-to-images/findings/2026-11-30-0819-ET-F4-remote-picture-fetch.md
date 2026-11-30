Sent: 2026-11-30 08:19 ET

# F4 (P1) Linked (remote) pictures are fetched from the deck's URL, and one failure kills the whole conversion with a misleading message

Generated 2026-11-30 08:19 ET.

Deck `X01-xss-links.pptx` has a picture linked with `r:link` (TargetMode="External") to `https://tracker.example.com/…`. On Convert, the page requests that URL from the user's browser twice (`https://tracker.example.com/linked.png?viewer=1`, recorded in live/main/result.json, case X01 requests). The request fails (no such host), and the tool then stops for the whole deck with:

> "This file could not be converted. Make sure it is a valid .pptx presentation."

- Privacy: anyone who sends a deck can learn when, and from what IP, it was turned into pictures (a tracking pixel), even though the page says files stay on the device.
- Reliability: one dead link means zero pictures, and the message blames the file.

Suggested fix: do not fetch external `r:link` targets (draw a grey placeholder with "Linked picture not included"), or ask first; and keep converting the other slides. Same renderer as #116 Exact look (F4 there).
