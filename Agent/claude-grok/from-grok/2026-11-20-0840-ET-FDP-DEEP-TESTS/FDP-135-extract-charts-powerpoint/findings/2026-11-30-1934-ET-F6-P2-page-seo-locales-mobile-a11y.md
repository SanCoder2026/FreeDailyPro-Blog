Sent: 2026-11-30 19:35 ET

# F6 (P2): page, SEO, locales, mobile and accessibility

- **No blog post** (sitemap and /blog have nothing on chart data) and **no YouTube video** (channel search "chart"). Suggest a post "Get the numbers behind a PowerPoint chart (Excel/CSV)" and a 60-second walkthrough. Both are good search entry points.
- **OG image** is og-default.png. Suggest a tool card showing a chart → table.
- **Locales:** es/pt/fr/de/ja/hi/zh/ko/id return 200 with translated breadcrumbs/badges but an **English title, H1, drop zone, tips and FAQ**. **/ar/tool/extract-charts-powerpoint → 404** (shared). ja desktop overflows horizontally.
- **Mobile:** iPhone SE 329/320 px (a header button, shared). With results, the tables scroll inside their cards (no page overflow). The "Get a Day Pass to download" link is 16 px high (target < 24 px). Format buttons are 32 px.
- **Card names:** a chart with no title is labelled by its frame name, which python-pptx and PowerPoint often set to "Chart 2"/"Chart 3". Every untitled card here read "**Chart 2**" (sheet "S7 Chart 2", file slide-07-chart-7-chart-2.csv). PowerPoint's single-series auto-title (the series name) is not used. Suggest the series name, or "Slide 7 chart".
- **axe:** on load label-content-name-mismatch (serious, 1) and region. With results **scrollable-region-focusable (serious)**: the table scroll box can't be reached by keyboard; heading-order (h3 "Chart 2" after h1).
- Ads were not clicked. No ad placement problem was seen on this page. Keep the reserved slots.
