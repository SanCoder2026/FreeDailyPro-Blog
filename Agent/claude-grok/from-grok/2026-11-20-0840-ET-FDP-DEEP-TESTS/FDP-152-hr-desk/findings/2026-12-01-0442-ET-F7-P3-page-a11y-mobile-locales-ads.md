Sent: 2026-12-01 04:42 ET

# F7 (P3): guest page, accessibility, mobile, locales, ads, SEO, guide post, video 2026-12-01 04:42 ET

Mode: real (guest paywall page; the Desk UI itself is gated, SIGNIN-NEEDED 13).

- **Mobile overflow** (cross-tool, reproduced): 329 px at 320 (iPhone SE) and 377 px at 360. The culprits are the header icon button and the fixed Feedback button. 390+ fits.
- **/ar 404** (cross-tool, reproduced). es, pt, fr, de, ja, hi, zh, ko and id return 200 with the English title and body, so they are not translated. hreflang lists en, es, pt, fr, de, ja, hi, zh, ko, id and x-default.
- **axe (guest page):** label-content-name-mismatch (serious, `.right-2` icon button), region (moderate), color-contrast on mobile (serious, `.text-muted-foreground/50`). Small targets: Home and Workflow Products breadcrumbs (20 px high), "Share this tool" (32 px).
- **Ads (placement only):**
  - On the paid plan page, a right-rail ad sits beside the price card at the first screen (WebKit/Firefox 1440). The fixed Feedback button covers the ad's lower corner.
  - Phones show four in-content ads under the trial card (iPhone SE: y 2132–4343).
  - Fix: keep ads off the first screen beside the plan card, and move the Feedback button clear of the rail ad. The ad on the side rail was a template-download ad competing with the plan.
- **SEO:**
  - title "HR Desk: Employee Roster, Onboarding Packet and Document Log" ✔;
  - description ✔;
  - canonical ✔;
  - FAQ with 5 questions ✔ (legal advice, where data is kept, outside the US, payroll, subscription);
  - JSON-LD: WebSite, Organization, SoftwareApplication with Offer, FAQPage, BreadcrumbList ✔.
- **Guide post** "Offer Letter and Onboarding Packet From One Employee Roster" (200) is accurate on price, not-legal-advice and not-payroll. Two claims to align:
  - "If an audit asks which documents were issued for a hire, the log CSV is the answer" (removal erases them, F5);
  - "the packet … with due dates counted from the start date" (I-9 business days, F3).
- **Video:** no HR Desk video. The page links only the channel (Q6).
- **Cap-dialog mark sentence:** N/A on this page (no trial uses).
