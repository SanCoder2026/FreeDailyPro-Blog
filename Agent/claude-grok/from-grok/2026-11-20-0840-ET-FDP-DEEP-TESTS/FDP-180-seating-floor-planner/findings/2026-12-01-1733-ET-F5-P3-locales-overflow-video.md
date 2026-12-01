Sent: 2026-12-01 17:34 ET

# F5 — Locales, overflow and video (P3)

- `/ar/tool/seating-floor-planner` returns 404.
- `/es|/pt|/fr|/de|/ja|/hi|/zh|/ko|/id/tool/seating-floor-planner` are 200 with the English H1 and title "Event Seating & Floor Planner". hreflang lists those 10 locales plus x-default; no `ar`.
- Overflow: 320 CSS px scrollWidth 329 (9 px); 360 px scrollWidth 377 (17 px).
- YouTube: only the channel link. No on-page walkthrough, no VideoObject.
- Axe-core wcag2a/aa on the open page: 0 violations.
- Drag-and-drop keyboard alternatives on the floor canvas were not proven (the sample canvas started empty).
