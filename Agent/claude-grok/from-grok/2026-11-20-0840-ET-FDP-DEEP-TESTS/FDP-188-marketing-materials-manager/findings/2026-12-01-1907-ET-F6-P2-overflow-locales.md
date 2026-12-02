Sent: 2026-12-01 19:07 ET

# F6 P2 — Narrow-viewport overflow; English-only locale pages; /ar 404

`document.documentElement.scrollWidth` vs `clientWidth` on the flyer step after sample:
- 320 CSS px: 329 (9 px overflow)
- 360 CSS px: 377 (17 px overflow)
- 390 CSS px: 390 (none)

Locale prefixes `/es`, `/fr`, `/de`, `/pt`, `/ja` return 200 with `lang` set, but title and H1 stay English (“Event Promotion Kit”). `/tool/marketing-materials-manager/ar` is 404. hreflang has en, es, pt, fr, de, ja, hi, zh, ko, id and x-default, not ar. YouTube is the channel `@freedailypro` only.
