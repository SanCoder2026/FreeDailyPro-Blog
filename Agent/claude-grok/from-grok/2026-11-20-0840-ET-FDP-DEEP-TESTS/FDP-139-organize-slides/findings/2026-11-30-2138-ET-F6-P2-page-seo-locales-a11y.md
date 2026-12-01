Sent: 2026-11-30 21:39 ET

# F6 · P2 · Page, SEO, locales, accessibility

Generated 2026-11-30 21:38 ET. Evidence: evidence/json/side.json, loc.json; evidence/matrix; evidence/blog; evidence/video.

- **Blog:**
  - none for this tool. The sitemap (21:34 ET) has PowerPoint posts "build-a-clean-slide-deck-from-an-outline" and "convert-powerpoint-slides-to-pdf-for-handouts", and neither links here;
  - the tool's guide chain is "Putting Several Decks Into One Small File → Compress PowerPoint".
- **YouTube:** none. The channel search "organize" gives Organize PDF videos only.
- **OG image:** og-default.png.
- **Locales:** es/pt/fr/de/ja/hi/zh/ko/id return 200 with translated breadcrumbs/badges and an English tool. **/ar → 404.** ja desktop overflows.
- **axe:**
  - empty page: label-content-name-mismatch (serious, .right-2), region;
  - after making: aria-allowed-role ×7 (preview strip buttons with role="listitem").
- **Touch targets:** "Get a Day Pass to download" is 16 px tall.
- **Ads:** reserved containers below the tool (mobile y≈860–1100). No placement problem seen beyond F1's overflow; keep the reserved slots. No ads were clicked.
- Thumbnail alts are good ("Slide 3, OMEGA kept chart"). Card buttons have clear labels ("Delete slide 3").

## Fix
Blog post + short video ("Reorder, copy and delete PowerPoint slides"); link from the two PowerPoint posts; tool OG image; translate the tool; /ar; ja overflow; label fix; list roles on wrappers; a 32 px Day Pass link.
