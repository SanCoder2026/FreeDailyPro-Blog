Sent: 2026-11-30 19:08 ET

# F8 (P2): deck quality, "wow", ease of use, mobile, accessibility, locales

Generated 2026-11-30 19:07 ET. LibreOffice renders in evidence/analysis/render; phone runs in evidence/results/m-iphone13, m-pixel7; matrix in evidence/matrix.

## Deck quality and wow: 3 of 5
- **Good:** consistent, tidy decks; 3 layouts × 6 looks all distinct (LK1–LK6 renders); brand colour drives the title band, accents and chart colours; real placeholders, so Outline view and Reuse Slides work; native charts; notes; slide numbers and footer; a 9-slide starter deck in about a minute.
- **Missing wow:** text-only slides with large empty areas (bullets fill the top third); no picture placeholders or photos in the starters; no icons or shapes; **no table slide** (the brief's "charts/tables": tables are not offered, and the hint sends users to Excel to PowerPoint); no image-only/full-bleed picture slide; no duplicate-slide button and no drag reorder (up/down only); no import from an outline, Markdown, Word or Excel, so text has to be retyped or pasted slide by slide (Q8).
- Ease of use is good: 3 numbered steps, live preview beside the editor, clear warnings, starters from PowerPoint Templates. Weak spots: the silent failures and lost work in F4, and the step-1 "Next" button turning off with no reason.

## Mobile
- iPhone 13 (WebKit) and Pixel 7 (Chromium emulation): the starter deck, a portrait photo and a chart build the same bytes as desktop (43,563 / 52,073 / 29,6xx B); cap dialog on Download.
- iPhone SE (320 px): 10 px horizontal overflow from a button and an input (matrix devices). 22–28 small targets per page, among them "Get a Day Pass to download" (16 px tall), the step tabs (32 px), the "Slide numbers" switch (24 px) and the palette file input (20 px).
- The thumbnail strip scrolls sideways (fine).

## Accessibility (axe)
- Step 1: none (main). Steps 2/3: `aria-allowed-role` (thumbnail buttons carry role="listitem"), `heading-order` (h3 "Presentation so far"). Whole page (matrix): `label-content-name-mismatch` (serious, 1), `region`.
- Thumbnail images: slide 1 alt "Slide 1 of 3", the rest alt "" (extra.json thumbAlts).
- Keyboard: 31 Tab presses from the top to the title field (the header comes first).

## Locales and SEO
- /ar/tool/slide-deck-maker returns **404** ("Hmm, we couldn't find that page"), although there is no ar hreflang. Same as #133 F10.
- es/pt/fr/de/ja/hi/zh/ko/id pages: the site header is translated, but **the tool itself is English** (title "Presentation Maker", subtitle, steps, fields, FAQ); ja desktop is 3 px too wide (1369/1366).
- Title, meta, canonical, hreflang (10 + x-default) are fine; og:image is the site default; JSON-LD has SoftwareApplication (offer $9.99/month only, no $3 Day Pass), FAQPage (matches the page) and BreadcrumbList. No video on the page (only the footer link to the YouTube channel).
- Ads: none were drawn in these automated sessions (the ad script logged "no_div"), so there are no ad placement findings. If ads show on this page, reserve a fixed slot away from the step tabs and the Download row.
