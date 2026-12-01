Sent: 2026-12-01 03:00 ET

# F5 · P3 · Page, copy, accessibility, mobile, locales

- **Mobile overflow** (cross-tool): 320 px → 329; 360 px → 377. Culprits: the header icon button (right edge 377) and the Feedback button. Evidence: `side/overflow.json`, the matrix iPhone SE row.
- **/ar/tool/freelancer-desk 404** (cross-tool). The es, pt, fr, de, ja, hi, zh, ko and id pages return 200, but the title, plan card, FAQ and details are English. Only the menu and one badge are translated. ja desktop has a horizontal overflow.
- **axe:**
  - desktop: label-content-name-mismatch (serious, ×1, `.right-2`) and region (moderate);
  - Pixel 7: color-contrast on the ad label text (serious, ×2). This is an ad placement or style fix only.
- **Copy:**
  - "Try one step first" labels Invoice Generator and Proposal Builder "(Premium Application)" but not Receipt Maker (Premium).
  - Details/When to use: "without handing your records to a subscription service" (this is a subscription).
  - The blog says "FreeDailyPro offers 200+ professional tools"; the header search says "Search 300+ tools".
  - /workflow-products shows the Desk with no price.
  - The paywall card's "Client packet ZIP… with statements" makes one statement per client.
- **SEO:**
  - present: title, meta, canonical, hreflang ×10 + x-default, FAQPage (5 Q&A), SoftwareApplication with Offer 29.99 USD/MON, BreadcrumbList;
  - the breadcrumb says Workflow Products, not Business & Documents (fine).
- **Video:** no tool video, only the channel link.
- **Blog** (quote-invoice-and-mileage-for-a-solo-client-job): consistent with the product. It names the limits (no e-mail, no tax advice, documents made elsewhere) and the price ($29.99, 7-day trial).
