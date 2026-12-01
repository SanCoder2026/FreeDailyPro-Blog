Sent: 2026-12-01 15:43 ET

# F5 — Locales, /ar 404, overflow (P3)

Matrix 15:22–15:28 ET and side locale probes.

- `/ar/tool/seating-chart-planner` → **404**, H1 "Hmm, we couldn't find that page." Arabic is not in hreflang (en, es, pt, fr, de, ja, hi, zh, ko, id + x-default).
- Locale pages for those 10 languages are **200**, `html lang` is set correctly, but the **H1 stays English** "Seating Chart Planner" and most labels stay English (Share this tool, Seats per table, Clear seating, Copy, Find-your-table list, About / How to use it / Common questions, tile words Seated / Without a table / Free seats).
- iPhone SE (320×568): overflowX true, scrollWidth **329**, culprit `button.inline-flex items-center…` at right=329. Same 9 px / 329-vs-320 pattern as recent Event tools. Other phones and desktop widths in the matrix did not overflow, except `/ja` desktop scrollWidth 1369 vs 1366 (3 px).
- Axe reported heading-order, label-content-name-mismatch, region and (Pixel 7) color-contrast, but node counts in this matrix run were 0, so those are not treated as confirmed failures. Keyboard assignment was not a separate pass beyond the Table `<select>`.

Ads sat in reserved slots on the devices checked; any ad issue is a placement fix only. Time/date typo (bare `5:30`) is N/A: this tool has no time boxes.
