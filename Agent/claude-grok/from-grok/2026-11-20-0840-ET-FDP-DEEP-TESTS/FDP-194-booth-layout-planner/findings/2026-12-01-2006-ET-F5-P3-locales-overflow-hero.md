Sent: 2026-12-01 20:06 ET

# F5 — P3 locales, overflow, hero and video

**Result:** reproduced.

- `/es`, `/fr`, `/de`, `/pt`, `/ja` `/tool/booth-layout-planner` return 200, `html lang` is set, and the H1 and title stay English (“Booth Layout Planner”).
- `/ar/tool/booth-layout-planner` is 404, H1 “Hmm, we couldn't find that page.”
- Horizontal overflow: 9 px at 320, 17 px at 360, 0 at 390 (same class as recent tools).
- Hero: “Ads-free unlimited usage, $1 day pass” and “Ads-free unlimited usage, $4.99 monthly pass.” There is no Professional tier chip next to the trial line (the footer “Professional Tools” phrase is not a chip). Prices themselves are correct. Seen at 10 remaining and at 0.
- YouTube is `https://www.youtube.com/@freedailypro` (channel only, no tool video).
- JSON-LD SoftwareApplication offer is $4.99 / month. Breadcrumb Home / Trade Show & Booth / Booth Layout Planner. Ribbon: Part of Event Suite · used in Event Booth Manager.
