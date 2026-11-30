Sent: 2026-11-30 14:13 ET

# F6 (PASS): no XSS, nothing fetched, nothing uploaded

Generated 2026-11-30 14:13 ET. Checked on Chromium, Firefox, WebKit, iPhone 13 emulation and Pixel 7 emulation.

**XSS**
- The test text included `<script>`, `<img onerror>`, `<svg onload>`, `<iframe>`, `<style>` with `url()`, and `javascript:`, `vbscript:` and `data:` links.
- None of it ran in the page:
  - no window.__xss_* flags set;
  - no alert, confirm or prompt dialog;
  - no request to any canary host.
- The preview is drawn as pictures (blob: images), so text is never inserted into the page as HTML.

**No stored or reflected path, so P0 is not reachable**
- The text lives only in React state; local and session storage hold no text.
- `?md=` / `?text=` / `#` in the URL are ignored (B08).
- "Share this tool" copies only the plain tool URL.

**Remote pictures are not fetched**
- 7 picture forms produced no request to *.fdp126-canary.invalid on any engine: https, http, data URI, a local path, no alt text, inside a link, inside a bullet.
- `<img>` tags and reference-style pictures were not fetched either.

**No uploads**
- The page only sent analytics POSTs (funnel.hit and insight.hit, at most 449 bytes). They held tool and page names, and none of the typed text.
- What the page says matches: "It is not sent anywhere".

**Opens and editable**
- 58 of 61 captured decks open in python-pptx. The 3 that don't contain control characters (F1).
- LibreOffice rendered all 10 decks chosen (fonts: Carlito, Inconsolata, Noto CJK, Noto Color Emoji).
- All text is in title and body placeholders or native tables, so it is fully editable.

**Engines and devices**
The output is byte-identical across all 5 runs (analysis/engines-identical.txt). Builds take about 1.5–2.3 s.
