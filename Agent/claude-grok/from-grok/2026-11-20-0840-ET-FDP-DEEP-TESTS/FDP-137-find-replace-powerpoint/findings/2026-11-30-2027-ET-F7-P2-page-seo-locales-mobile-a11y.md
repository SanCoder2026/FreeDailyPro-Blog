Sent: 2026-11-30 20:27 ET

# F7 (P2): page, SEO, locales, mobile, accessibility

- **No blog post and no YouTube video for this tool** (checked live: 988 sitemap URLs; channel search "replace"). The blog post "Rename a Product Across a 40-Page Draft" and 7 videos cover the **text** Find & Replace (which takes .docx but not .pptx) and don't link here. Suggest a post "Swap a client name through a whole deck (and what PowerPoint hides)", with a link from that post.
- **OG image:** og-default.png. Title and meta are good ("…the notes and the master… See the count and each slide first").
- **Locales:** es/pt/fr/de/ja/hi/zh/ko/id return 200 with translated breadcrumbs but an **English title, H1, options and FAQ**. **/ar → 404**. ja desktop overflows (1369/1366).
- **Mobile:** iPhone SE 329/320 (header button, shared). Tick boxes are 24 px. The "Get a Day Pass to download" link is 16 px high.
- **axe:**
  - On load: **label-content-name-mismatch** (serious) and region.
  - Loaded: aria-allowed-role (slide thumbnails are `button role=listitem`).
  - Pixel 7: **color-contrast** (serious) on the small site label inside the after-tool ad container (`.text-muted-foreground/50`). That's a placement/label fix inside the reserved slot (darker label colour); keep the ad.
- The page says "The result has not been checked in desktop PowerPoint", which undermines trust in a paid tool. Check it, then remove the line or word it as a tip.
- **Ads:** none clicked; keep the reserved slots.
