Sent: 2026-11-30 07:53 ET

# F4 (P1): Exact look fetches remote pictures linked from the deck, and fails if they don't load

- **Deck:** X01-xss-links.pptx, slide 4, has a picture with `r:link` → `https://tracker.example.com/linked.png?viewer=1` (TargetMode External).
- **Exact look (X02):** the page requested that URL twice from the user's browser (an image request and a fetch; live/main/result.json reqs, case X02). The console showed `ERR_CONNECTION_CLOSED`, and the build failed with "The web page could not be made." (no HTML).
- **Text mode:** the linked picture is skipped silently. It is not counted or listed, and there is no request.
- **Why it matters:** a deck author can learn who converted the deck and when (IP and time), and the page says "Runs on your device" without mentioning this. One missing picture should not kill the whole conversion.
- **Likely shared:** it is in the shared pptxRasterize / aiden0z renderer (also used by #114 and #115). Worth a cross-tool check.
