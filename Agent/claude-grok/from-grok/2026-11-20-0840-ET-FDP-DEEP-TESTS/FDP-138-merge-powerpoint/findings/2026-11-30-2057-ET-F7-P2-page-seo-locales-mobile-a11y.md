Sent: 2026-11-30 20:58 ET

# F7 · P2 · Page, SEO, locales, mobile, accessibility

Generated 2026-11-30 20:57 ET. Evidence: evidence/json/side.json, loc.json; evidence/matrix; evidence/blog; evidence/video.

- **Blog:** none for this tool. The sitemap (checked 20:45 ET) has blog posts for merge-pdf, merge-video, audio-merger and mail merge only.
- **YouTube:** none. The channel search "merge" gives 20 results (PDF, video, audio, mail merge), none for PowerPoint.
- **OG image:** og-default.png. Suggest a tool image (two decks → one).
- **Locales:** es/pt/fr/de/ja/hi/zh/ko/id return 200 with translated breadcrumbs and badges, but the tool title, H1, tip and FAQ stay English. **/ar/tool/merge-powerpoint → 404** while ar-SA visitors land on the English page. ja desktop has horizontal overflow.
- **Mobile:** iPhone SE 320 px viewport, scrollWidth 329 (a full-width button). After a merge, the thumbnail strip is wider than the screen on iPhone 13/SE (intended horizontal scroll; check it is contained). "Get a Day Pass to download" link is 16 px tall.
- **axe:**
  - empty page: label-content-name-mismatch (serious, .right-2), region (moderate);
  - after a merge: aria-allowed-role ×9 (buttons with role="listitem" in the slide strip), heading-order.
  - 3 slide thumbnails have empty alt; the 3 that are labelled read "First slide of D1-alpha.pptx" and "Slide 1 of 9".
- **Ads:** containers reserve their height (340 px around a 320 px unit) below the drop zone. No placement problem was seen; keep the reserved slots. No ads were clicked.
- Keyboard: 6 Tab stops from the top to the drop zone (fine).

## Fix
Write a blog post and a short video ("Merge PowerPoint decks and keep each design"). Add a tool OG image. Translate the tool strings, add /ar or redirect it, and fix the 9 px SE overflow and the ja overflow. Use role="list"/"listitem" on wrappers rather than on buttons, give thumbnails alts, and make the Day Pass link 32 px+.
