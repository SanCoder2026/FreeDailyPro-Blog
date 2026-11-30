Sent: 2026-11-30 15:47 ET

# F9 (PASS): the core theme rewrite is correct and .pptx stays in the browser

Generated 2026-11-30 15:47 ET. *sim* outputs: 22 captured on Chromium, 16 engine/device copies and 2 paste-test outputs.

- **Colours.**
  - The twelve colours are written as srgbClr in the right slot and order: clrScheme order dk1, lt1, dk2, lt2, accent1–6, hlink, folHlink (orderOK true in every output).
  - The picker and hex box agree (A08 via the native colour input).
  - Bad hex is rejected with a clear message: "Accent 1 must be a six-digit colour such as 2563EB." (A10 "12345G", A11 "#FFF").
- **Fonts.**
  - Heading/body Latin fonts change (major/minor).
  - East Asian, complex-script and the 30 per-script fonts are preserved (B02, A15), so CJK/Arabic/Hebrew text keeps a fitting font.
  - In LibreOffice the RTL paragraphs stay right-aligned and the CJK text renders with Noto CJK (analysis/theme-before-after.jpg).
- **Theme name** is written to theme, clrScheme and fontScheme, escaped correctly in theme1.xml (A12); see F3 for the edge cases.
- **Multi-master.** Both themes change (B01); the info line says "2 themes (only the first is shown; colours and fonts change in all)".
- **New content follows the theme.** Adding new slides, a default shape and a chart to the outputs (render129.py apply) picks up the new accents, dk/lt and fonts (A02, B01, A15). The page's claim holds.
- **Package.**
  - .potx gets the template main content type; .pptx the presentation type (A03).
  - Every output is well-formed XML, except F3's control-character case.
  - 21 of 22 Chromium outputs open in LibreOffice (analysis/lo-open-all.txt); the exception is A13 (F3). Hidden slides are not printed, so the PDF page counts are lower for K01 and .ppt/.odp. Parts are deflated.
- **Slides to keep.**
  - "First" keeps slide 1, drops the rest with their notes, pictures and charts, and drops the stale thumbnail.
  - "None" leaves the master, 11 layouts and theme with no orphan slide parts (only the master logo stays in media).
  - app.xml slide titles are rebuilt.
- **Remove notes/comments/author** works for All and First (A04, A07, B06, B07): notes, comments, author, last-modified-by and company are removed. See F1 for None and F2 for what it does not cover.
- **Privacy in transit.**
  - No POST carries file content for .pptx (posts [] for every .pptx case; insight/funnel hits carry only metric names).
  - Nothing is kept after reload (back to "Drop a PowerPoint file"); no IndexedDB; localStorage holds only usage/device/recent-tools keys.
  - .ppt/.odp/.potx/.pptm uploads are the disclosed server path (F5 for the .potx/.pptm wording).
- **Engines.** Byte-identical content on Chromium, Firefox, WebKit, iPhone 13 and Pixel 7 emulation (analysis/engines-identical.txt).
- **Speed.** Read in about 2.5 s and build in about 2–2.5 s (500 ms debounce) for 45–330 KB decks.
