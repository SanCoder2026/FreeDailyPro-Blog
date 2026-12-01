Sent: 2026-12-01 16:57 ET

# F6 — P3: locales, overflow, video

- `/ar/tool/guest-manager` is 404 (“Hmm, we couldn't find that page”).
- `/es`, `/pt`, `/fr`, `/de`, `/ja`, `/hi`, `/zh`, `/ko`, `/id` are 200 with English H1 and title.
- Canonical and 11 hreflang tags (10 locales + x-default; no `ar`).
- Overflow: 320 CSS px scrollWidth 329; 360 px 377 (9–17 px).
- YouTube: channel link only (`https://www.youtube.com/@freedailypro`). No tool-page walkthrough, no VideoObject.
- Axe-core (wcag2a/aa) on the open page: 0 violations reported. Ads sit in reserved slots; do not suggest removing them.

Suggested direction: translate H1 on locale pages; do not 404 `/ar` if Arabic is in scope. Tighten 320/360 overflow. A tool-page walkthrough would close check 10.
