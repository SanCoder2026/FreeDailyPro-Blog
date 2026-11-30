Sent: 2026-11-30 14:47 ET

# F6 (P2/P3): content, platform and duplicates

Generated 2026-11-30 14:47 ET.

**SEO and indexing**
- Title: "PowerPoint Templates - Download .pptx and .potx | FreeDailyPro". The meta, H1, canonical, SoftwareApplication and FAQPage JSON-LD are all good.
- og:image is the site default (P3).
- hreflang lists en plus 9 locales and x-default. All 9 return 200, but the title, H1, cards and FAQ are English. /ar returns 404, and ar is not listed (consistent) (Q4).

**Blog and video**
- Blog: /blog/powerpoint-templates, /blog/free-powerpoint-templates and /blog/pitch-deck-template all show "Post Not Found". There is no post for one of the highest-volume searches in the category (P3).
- YouTube: no PowerPoint templates video among the channel uploads (P3).

**Layout and accessibility**
- iPhone SE (real WebKit 320 px): scrollWidth 329, a 9 px horizontal overflow caused by a button row. ja desktop: 1369 against 1366.
- Phones:
  - "Preview and download" and the thumbnail buttons are 32 px tall;
  - "Get a Day Pass to download" is 16 px;
  - the breadcrumb "Home" is 20 px.
- axe:
  - heading-order: the card titles are h3 under h1;
  - label-content-name-mismatch (serious, 1) on desktop Chromium;
  - region (1);
  - after a preview, aria-allowed-role on 9 nodes (`button role="listitem"` in the thumbnail strip).
- Thumbnails 2–n have an empty alt. Their buttons carry "Show slide n".
- It takes 27 Tab presses to reach the first template.

**Duplicates and ladder**
- **Presentation Maker (Premium):** it opens these same 8 templates and adds editing, looks and brand. It is the upgrade path, but this page does not say so (Q2).
- **Markdown to PowerPoint and Word/Excel to PowerPoint (Professional):** they share the same 5 looks.
  - A template here, such as Sales proposal in Warm, cannot be fed text from them.
  - Cross-links would help: "Write your own in Markdown with the Warm look".
- **PowerPoint Template and Theme Maker (Professional):** it recolours or refonts a deck into a .potx. Because these templates hard-code colours (F2), running one of them through it changes only part of the deck.
- **Related tools:** this page lists Presentation Converter, PowerPoint to PDF, PowerPoint to Images and Extract from PowerPoint. It does not list Theme Maker, Markdown to PowerPoint or Presentation Maker.

**Keep, merge or remove:** keep. Demand is high ("powerpoint templates" is a head term). It is the natural entry to Presentation Maker.

**Ads:** none were seen in the tool area during the runs. No ad finding.
