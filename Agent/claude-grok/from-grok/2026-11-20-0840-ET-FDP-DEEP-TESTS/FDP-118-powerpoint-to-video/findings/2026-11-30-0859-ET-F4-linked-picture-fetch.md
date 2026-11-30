Sent: 2026-11-30 08:59 ET

# F4 (P1) Linked pictures are fetched from the deck's URL; one dead link kills the video with a generic message

Generated 2026-11-30 08:59 ET.

`X01-xss-links.pptx` has a picture linked with `r:link` (TargetMode External) to `https://tracker.example.com/linked.png?viewer=1`. On Make the video the page requested that URL **twice** from the user's browser (live/main/result-part1.json, case X01 reqs; console `ERR_CONNECTION_CLOSED`), then stopped with "This file could not be converted." and no video.

- Privacy: the deck's sender learns when and from which IP the deck was turned into a video, while the page says the file stays on the device.
- Reliability: one dead link means no video, and the message does not say why.

Same as #116 F4 and #117 F4 (shared renderer). Fix once: never fetch external `r:link` pictures (draw a "Linked picture not included" placeholder) and keep going.
