Sent: 2026-11-30 12:56 ET

# F10 (P2/P3): content, platform, accessibility, duplicates

Generated 2026-11-30 12:56 ET.

**Content and SEO**
- **Blog:**
  - /blog/excel-to-powerpoint and /blog/how-to-turn-excel-into-powerpoint → "Post Not Found";
  - no excel-to-powerpoint post in the blog index;
  - no "Guides and next steps" section on the tool page.
- **YouTube:** no Excel to PowerPoint video among 992 channel items (lists fetched today for #123 and reused). Excel to PDF, PDF to Excel and the CSV converter have videos.
- **SEO:**
  - title "Excel to PowerPoint Online - Table Slides From .xlsx", good description, canonical, 3 JSON-LD blocks;
  - og:image is the default;
  - hreflang en/es only, yet /de, /hi and /ja return 200 and /ar returns 404.
- **The guide:**
  - "Values only … Up to 100 slides … The result has not been checked in desktop PowerPoint", which is honest;
  - mostly correct, except the hidden-content claim (F1), "Most slides" (F6) and the 50 MB vs 25 MB text (F7).

**Platform and accessibility**
- **Overflow:**
  - iPhone SE (320 px): scrollWidth 329, caused by a button;
  - ja desktop overflows horizontally;
  - other devices OK.
- **Small tap targets:** sheet, header and title checkboxes are 24×24 px on iPhone 13, and "Get a Day Pass to download" is 16 px tall.
- **axe issues:**
  - aria-allowed-role: 4 slide thumbnails are buttons with role=listitem;
  - heading-order: an h3 "Presentation";
  - label-content-name-mismatch: 1;
  - region: 1;
  - colour contrast on the "Advertisement" label under the ad.
  - The ad item is a placement fix only: give the label a contrasting colour in the reserved slot.
- **Keyboard:** 27 Tabs to reach the drop zone.
- **Labels:** checkboxes and number inputs are properly labelled (role=checkbox, aria-checked, label for=).

**Duplicates and overlap**
- **No duplicates.**
- **Shared deck engine:** Markdown to PowerPoint ("| a | b |" tables) and Word to PowerPoint share the builder. Pasting a CSV as a markdown table gives the same result, so this is a ladder, not a duplicate.
- **Same parser:** Excel to PDF is a sibling, but accepts .xlsm (F7).
- **Reverse direction:** Extract Charts From PowerPoint.
- **Gap:** no Excel/CSV-to-chart tool exists (/tool/excel-to-chart, chart-maker and csv-to-chart → "Tool Not Found"). Charts never become native charts here (Q3).
