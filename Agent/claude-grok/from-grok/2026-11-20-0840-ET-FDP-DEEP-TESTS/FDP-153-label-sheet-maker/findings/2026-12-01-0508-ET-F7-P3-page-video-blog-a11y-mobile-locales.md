Sent: 2026-12-01 05:09 ET

# F7 (P3): page text, video, blog, accessibility, mobile, locales 2026-12-01 05:08 ET

- **FAQ "Which label sheets does it support?"** names 4 sheets (5160, 5163, L7160, L7163). The list has 6: 5392 name badge inserts and L7165 are missing from the answer.
- **Limitations** say "Barcodes use the narrowest bar width that scanners read reliably", but the code uses the widest that fits (F4).
- **Project bar:** a label tool shows "Project: My event" and the guest-pass "pass key" warning (reproduced from #151). It confuses someone printing address labels; the guest-name button is the only link to the project.
- **Video** 8Whscyaabvk ("How to Print Address Labels on Avery Sheets with Label Sheet Maker", 1:09, uploaded 2026-10-16), downloaded and checked frame by frame (`video/frames-tile.png`, `frame-38s.png`):
  - it shows the address flow on 5160 with the current form, but the button reads **"Test page (free)"** (now gated, F1) and the header says "200+ tools";
  - it doesn't show the live preview, the product/barcode mode, the custom grid or the 5392/L7165 sheets.
- **Blog:** no post is about this tool. The two "Guides and next steps" links are "Manage Hotel Rooming Lists and Arrivals" and "Print an Open House Sign-In Sheet", which mention labels only in passing.
- **SEO:**
  - title "Label Sheet Maker - Print Address and Shipping Labels" ✔;
  - description ✔;
  - canonical ✔;
  - one H1 ✔;
  - JSON-LD: WebSite, Organization, SoftwareApplication+Offer, VideoObject, FAQPage, BreadcrumbList ✔;
  - og:image is the site default;
  - 1 image in main without alt.
- **Mobile:** iPhone SE 388 px at 320; 383 at 320/360 in the side check. Culprits: the header button (cross-tool) **and this tool's "How labels are separated" select** (right edge 383). 390+ fits.
- **/ar 404** (cross-tool). es, de, fr, hi, pt, ja, zh, ko and id are 200 with `lang` set but English text.
- **axe:** label-content-name-mismatch (serious, header icon button), region (moderate), color-contrast on mobile (serious). The form controls have names (`aria-label` on Copies, Start, Text position, separator, currency, barcode type).
- **Ads:** on phones, the first ad sits after the tool and project bar (iPhone SE y≈1459), with no overlap ✔. No placement fix needed.
- **Payment:** Quick Buy opens the "Day Pass, $1 … Email … Continue to payment" prompt (stopped there). The cap dialog offers $4.99 monthly and the $1 Day Pass ✔.
