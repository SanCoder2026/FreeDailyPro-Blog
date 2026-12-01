Sent: 2026-12-01 18:07 ET

# F5 — P3 locales, overflow, YouTube

**Result:** reproduced, same pattern as #175–#182.

- `/ar/tool/booth-manager` 404 (English "Page not found").
- `/es` `/fr` `/de` `/pt` `/ja` `/zh` 200, `lang` attribute follows the prefix, title and H1 stay English: "Event Booth Manager - Exhibitors, Layout, Lead Capture."
- hreflang: en, es, pt, fr, de, ja, hi, zh, ko, id, x-default. No `ar`.
- Overflow: 320 CSS px → 9 px; 360 CSS px → 17 px.
- YouTube: channel `https://www.youtube.com/@freedailypro` only. No VideoObject.
- Axe wcag2a/aa: 0 violations on the post-reload floor step (one snapshot, not a full audit).
- CJK and Arabic exhibitor names printed in the list and in the Ctrl+P PDF. Long-name overflow on a booth label was not exercised on an official floor file (canvas labels were 1–20).
