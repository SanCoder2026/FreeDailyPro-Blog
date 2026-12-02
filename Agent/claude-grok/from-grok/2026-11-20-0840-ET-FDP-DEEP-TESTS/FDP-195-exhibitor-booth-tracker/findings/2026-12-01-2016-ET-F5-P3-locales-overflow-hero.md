Sent: 2026-12-01 20:17 ET

# F5 — P3 locales, overflow, hero and video

**Result:** reproduced.

- `/es`, `/fr`, `/de`, `/pt`, `/ja` `/tool/exhibitor-booth-tracker` return 200, `html lang` is set, and the H1 and title stay English (“Exhibitor and Booth Tracker”).
- `/ar/tool/exhibitor-booth-tracker` is 404, H1 “Hmm, we couldn't find that page.”
- Horizontal overflow: 9 px at 320, 17 px at 360, 0 at 390.
- Hero: “Ads-free unlimited usage, $1 day pass” and “Ads-free unlimited usage, $4.99 monthly pass.” There is no Professional tier chip. Prices themselves are correct. Seen at 10 remaining and at 0.
- YouTube is `https://www.youtube.com/@freedailypro` (channel only).
- JSON-LD SoftwareApplication offer is $4.99 / month. Breadcrumb Home / Trade Show & Booth / Exhibitor and Booth Tracker. Ribbon: Part of Event Suite · used in Event Booth Manager.
