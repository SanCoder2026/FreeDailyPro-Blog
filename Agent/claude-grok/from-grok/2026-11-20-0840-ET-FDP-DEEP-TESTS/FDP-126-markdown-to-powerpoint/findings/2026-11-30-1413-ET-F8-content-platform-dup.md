Sent: 2026-11-30 14:13 ET

# F8: content, SEO, locales, platform, accessibility and duplicates

Generated 2026-11-30 14:13 ET.

**Content**
- **Blog:** none. /blog/markdown-to-powerpoint, /blog/markdown-to-pptx and /blog/how-to-convert-markdown-to-powerpoint all return "Post Not Found", and the page has no guide links.
- **YouTube:** no video for this tool. The channel lists (992 titles, copied from #123 today) have only Markdown Editor and Markdown↔HTML videos.

**SEO**
- **Good:**
  - title "Markdown to PowerPoint Online - Slides From Text | FreeDailyPro";
  - a strong meta description;
  - canonical, one H1, 4 H2s.
- **Gaps:**
  - og:image is the default og-default.png;
  - **hreflang now lists 10 languages plus x-default**, but on es/pt/fr/de/ja/hi/zh/ko/id the title, meta, H1, tool controls and FAQ are English. Only the site shell is translated (for example "Schnellkauf"); de has a 7 % English-word ratio over 179 words because most of the tool is not in the counted text. Untranslated alternates make duplicate-content signals (P2, Q4);
  - /ar returns 404 and is not in hreflang (consistent).
- **Geo:** prices show as $1/$4.99 in every geo. The EU consent banner appears for de-DE and fr-FR. html lang stays en on the English URL.

**Platform**
- **iPhone SE (WebKit 320 px):** the layout widens to 329 px, a 9 px horizontal overflow (also #125).
- **ja desktop:** 1369/1366 px overflow.
- **iPhone 13 and SE tap targets:** the mode, example and look buttons are 32 px tall; "Get a Day Pass to download" is 16 px tall.
- **All other devices:** no overflow.

**Accessibility (axe)**
- **Empty editor:** 0 violations.
- **With a deck:** 4 × aria-allowed-role (minor). The thumbnail buttons have role="listitem".
- **Matrix desktop:** label-content-name-mismatch (serious) and region (moderate). Pixel 7: 0.
- **Labels:** the textarea is labelled "Presentation text". The mode and look buttons use aria-pressed (good). The main preview image has alt text "Slide 1 of 4". The thumbnail images have empty alt text, which is fine because their buttons are labelled "Show slide N".
- **Keyboard:** 29 Tabs to reach the textarea.

**Duplicates and overlap (check 22)**
- **Presentation Maker** (/tool/slide-deck-maker, Premium Application, $3 day / $9.99 month, 2 trial uses) builds slides "from your own text" with the **same 5 looks + Your brand**, plus layouts and a brand-palette import. This is a ladder, not a duplicate, but the page does not say so (Q3).
- **Word to PowerPoint** and **Excel to PowerPoint** feed the same markdownDeck builder. F1, F4 (uncompressed) and the link filter (F2) apply to all three.
- **AI Presentation Maker** (AI Studio, sign-in, $19.99/month add-on) is a different job: prompt to deck.
- **Markdown Editor** and **Markdown↔HTML Converter** (Text & Writing) don't link here, and this page doesn't link to them. Its related links are Presentation Converter, PowerPoint to PDF, PowerPoint to Images and Extract from PowerPoint, not Word, Excel or Images to PowerPoint (P3).
- **Keep:** high demand ("markdown to pptx", "markdown to powerpoint", Marp/Slidev users), fast, private.
