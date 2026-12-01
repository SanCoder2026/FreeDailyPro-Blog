Sent: 2026-12-01 16:15 ET

# F5 — P3: locales, overflow and video

- `/ar/tool/accommodation-manager` is **404** ("Hmm, we couldn't find that page"). Hreflang lists en, es, pt, fr, de, ja, hi, zh, ko, id and x-default, not `ar`.
- `/es`, `/pt`, `/fr`, `/de`, `/ja`, `/hi`, `/zh`, `/ko`, `/id` return 200 with `lang` set and translated chrome / breadcrumb (for example "Planificación de Eventos", "イベント計画"), but the H1, document title and tagline stay English: "Event Hotel & Rooming Manager - Rooming List, Arrivals."
- Overflow: 320 CSS px scrollWidth **329**. 360 px scrollWidth **377**. Same class of overflow as #171. Ads appear in reserved slots — placement only; do not recommend removing ads.
- YouTube: only `https://www.youtube.com/@freedailypro`. No tool-page walkthrough, so there is nothing to compare with the live four-step UI.
- This ConnectedApp FAQ does not repeat the Professional #171 sentence that a share counts only "if each names the other." The live rule remains one-way when dates and hotel match.

Suggested direction: translate H1 and tagline; do not 404 `/ar` if Arabic is in scope. Tighten the 320/360 overflow. A short walkthrough would close the YouTube check. Locale issues are site-wide.
