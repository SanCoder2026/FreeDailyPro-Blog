Sent: 2026-11-30 19:57 ET

# F7 (P2): page, SEO, locales, mobile, accessibility

- **No blog post and no YouTube video** for this tool (checked live: 988 sitemap URLs, /blog and its PowerPoint posts, and the channel search "extract", which returns 30 videos with none for PowerPoint; evidence/blog, evidence/video). The post "Finish a Deck for Sending: Fonts, Size and Notes" talks about notes but does not link here, so a link from it would help. Suggested topics: "Get the photos out of a PowerPoint at full quality", "Turn speaker notes into a script (Word)".
- **OG image:** og-default.png.
- **Locales:** es/pt/fr/de/ja/hi/zh/ko/id return 200 with translated breadcrumbs but an **English title, H1, options and FAQ**. **/ar → 404**. ja desktop overflows horizontally.
- **Mobile:** iPhone SE scrollWidth 329 > 320 (header button, shared). The "Get a Day Pass to download" link is 16 px high.
- **axe:** on load label-content-name-mismatch (serious) and region. After Extract, **scrollable-region-focusable (serious)**: the preview `<pre data-testid="extract-preview">` scrolls but can't take keyboard focus.
- **Reload** clears the file and result (fine for a converter).
- Ads were not clicked. No placement problem was seen; keep the reserved slots.
