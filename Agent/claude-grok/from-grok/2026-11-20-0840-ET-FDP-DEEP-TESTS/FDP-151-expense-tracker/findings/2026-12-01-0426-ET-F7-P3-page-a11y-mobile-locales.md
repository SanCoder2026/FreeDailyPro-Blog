Sent: 2026-12-01 04:27 ET

# F7 · P3 · Page: labels, accessibility, mobile, locales, video

- **Unlabelled fields: reproduced** (axe on a filled page, `live/side/side.json`):
  - The **Amount** box has no accessible name (axe `label`, critical). The visible "Amount (USD)" is not tied to it.
  - **Vendor/Client** has only placeholder "Optional".
  - The **Open project** file input has no label.
  - Also: `aria-hidden-focus` (aside, serious) and one `color-contrast` (serious).
- **Mobile overflow: reproduced.** At 360 px the page scrolls sideways to 377 px. The culprits are a button row (`BUTTON.inline-flex… r=377`, `r=365`): `live/page/mobile-360.png`, `live/page/page.json`.
- **/ar 404: reproduced** (`/ar/tool/expense-tracker` → 404 "Hmm, we couldn't find that page"). The /es /de /ja /fr /hi pages return 200 with the English H1 "Expense Tracker".
- **YouTube:** the linked video (4Wn1vw-Rl9w) is titled "How to Use Expense Tracker – Free Step-by-Step Walkthrough", but the tool is a Premium Application (Q3).
- **SEO:** title, description, canonical, H1, hreflang (10 + x-default) and JSON-LD (SoftwareApplication, VideoObject, FAQPage, BreadcrumbList) are present ✔. The meta description mentions "export a CSV for your bookkeeper"; see Q4.
- **Cap dialog mark sentence: reproduced** ("Either pass also … removes the 'Created with FreeDailyPro.com' mark from your PDFs and images"). This page's CSV, Excel and ZIP never carry a mark. Whether the PDF does is a rerun row.
- **beforeunload:** closing the tab with unsaved entries prompts ✔ (`unloadDialog`).
- **Matrix** (`matrix/matrix-results.json`):
  - 10 devices (Chromium, Firefox and WebKit included) load with status 200, and the only console errors are ad scripts.
  - Phones of 375 px and wider show no sideways scroll; the overflow appears at 360 px.
  - Axe on desktop: `label-content-name-mismatch` (serious). Axe on Pixel 7: `label` (critical, the Amount box).
  - 6 geo profiles show the same plan strip.
