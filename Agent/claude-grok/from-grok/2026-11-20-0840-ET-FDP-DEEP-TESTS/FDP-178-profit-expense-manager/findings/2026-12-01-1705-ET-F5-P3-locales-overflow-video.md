Sent: 2026-12-01 17:06 ET

# F5 — P3: locales, overflow, video

- `/ar/tool/profit-expense-manager` is 404.
- `/es`, `/pt`, `/fr`, `/de`, `/ja`, `/hi`, `/zh`, `/ko`, `/id` are 200 with English H1 and title.
- Canonical and 11 hreflang tags (10 locales + x-default; no `ar`).
- Overflow: 320 CSS px scrollWidth 329; 360 px 377.
- YouTube: channel link only. No tool-page walkthrough, no VideoObject.
- Axe-core (wcag2a/aa) on the open page: 0 violations reported. Ads sit in reserved slots; do not suggest removing them.

Suggested direction: translate H1 on locale pages; do not 404 `/ar` if Arabic is in scope. Tighten 320/360 overflow. A tool-page walkthrough would close check 10.
