Sent: 2026-12-01 15:57 ET

# F5 — Locales, /ar 404, overflow (P3)

Side locale probes (desktop 1280) and the official tool page.

- `/ar/tool/vendor-quote-comparison` → **404**, H1 "Hmm, we couldn't find that page." Arabic is not in hreflang (en, es, pt, fr, de, ja, hi, zh, ko, id + x-default).
- Locale pages for those 10 languages are **200**, `html lang` is set, but the **H1 stays English** "Vendor Quote Comparison" and the title stays English.
- Horizontal overflow at 1280 CSS px on es (scrollWidth 1283), pt (1314), fr (1299), ja (1327), id (1322). de, hi, zh, ko did not overflow at 1280. Matrix (15:55 ET): iPhone SE 320 is 9 px wider (scrollWidth 329, culprit a button at right=329), the same 329-vs-320 pattern as recent Event tools. Other phones and 1366/1440/1920 desktops did not overflow, except /ja desktop scrollWidth 1369 (3 px).

Time fields on this page are `type=date` (ISO). Import dates must be year-month-day; MM/DD and DD/MM are rejected rather than swapped. The UTC-today expiry issue is in F2, not a typo in the date box.
