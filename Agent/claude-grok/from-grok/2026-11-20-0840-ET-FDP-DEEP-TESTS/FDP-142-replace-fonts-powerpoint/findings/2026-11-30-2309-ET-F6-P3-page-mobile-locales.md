Sent: 2026-11-30 23:10 ET

# F6 (P3): page, mobile, locales, content

Generated 2026-11-30 23:09 ET. Evidence: evidence/results/side/side.json + phone-360/390.jpg; evidence/matrix (matrix-results.json, devices, locales, a11y); evidence/blog.

- **Mobile:** with R1 dropped, scrollWidth 552 at 360 and 390 px; the culprit is the Before preview (`FIGURE` / `IMG.w-full max-w-xl`) next to the table. Before a file: iPhone SE 329/320 (header, cross-tool); other 9 devices fit.
- **Locales:** /ar 404 (cross-tool); es/pt/fr/de/ja/hi/zh/ko/id 200 with English titles and text.
- **Video:** none (only the channel link in the footer).
- **Blog:** no post for this tool. "Finish a Deck for Sending: Fonts, Size and Notes" (Presentation Studio) has "Fonts" in its title but no font step and no link here.
- **Related links (main area):** Add Slide Numbers, Presentation Converter, PowerPoint to PDF, PowerPoint to Images, Extract from PowerPoint. Find & Replace PowerPoint and Template Theme Maker are not linked; Find & Replace PowerPoint links here.
- **a11y (axe, serious):** label-content-name-mismatch (desktop), color-contrast (Pixel 7).
- **Wording:** drop box "in your browser" while .ppt is uploaded (F4).
- Ads: placement only. The 552 px overflow happens with the preview, not an ad; keep ad slots reserved below the tool area.
