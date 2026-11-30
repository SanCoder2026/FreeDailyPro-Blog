Sent: 2026-11-30 14:13 ET

# F2 (P2, security hygiene): any link target becomes a live hyperlink

Generated 2026-11-30 14:13 ET. Case A08-links (identical on all 5 engine runs), plus A07 and A09.

**Written as clickable hyperlinks in the .pptx, with no filtering:**
- `javascript:alert(document.domain`, `JaVaScRiPt:alert(1`
- `vbscript:msgbox(1`
- `data:text/html,<script>alert(1`
- `file:///C:/Windows/System32/calc.exe`
- a UNC path `\\fdp126-canary.invalid\share` and `file://fdp126-canary.invalid/share/x`

Relative links (`/docs/page`, `#section`) are also written as external links that go nowhere.

**Never executed on the site.** The preview is drawn as pictures, and the page's link list keeps only http(s)/mailto (pptxRasterize). No dialog or script flag appeared on any engine.

**Risk is in the deck**
- People paste Markdown from chat or AI output, READMEs and web pages.
- A deck that carries file:// or UNC links can open local programs (PowerPoint shows a warning) or send Windows credentials to a remote host when someone clicks the link in slide show.

**Related parsing bugs**
- **URLs with ")" are cut short.** `https://en.wikipedia.org/wiki/Foo_(bar)` becomes `…Foo_(bar`, and a stray ")" shows on the slide. The same happens to every link above.
- **Raw HTML becomes links.** URLs inside raw HTML (`<img src=…>`, `<script>…fetch('…')`, `<style>url(…)`) turn into blue links in the middle of literal tag text.
- **Not supported:**
  - reference links `[a][r1]` stay as literal text, and their definition line becomes a link line;
  - a picture inside a link leaves `[](https://…)`.

**Fix**
- Allow only http, https and mailto; write anything else as plain text.
- Parse balanced parentheses in URLs.
- Support reference links, or remove their definition lines.
