Sent: 2026-12-01 14:24 ET

# F5 — P3 — Locales, mobile overflow and accessibility

## Locales

`/ar/tool/merchandise-order-sheet` is a 404. Locale URLs for es, pt, fr, de, ja, hi, zh, ko and id return 200, with an English H1 and tagline and translated chrome. After hydration, hreflang lists those locales plus en and x-default (no `ar`).

## Mobile overflow

At 320 CSS px the scroll width was 329 px; at 360 it was 377 px; at 390, no overflow. Culprit lists were empty in this run (site chrome / pricing row, same family as #168). Ad findings stay placement-only.

## Accessibility

The device-matrix axe run reported:

- Desktop: `label-content-name-mismatch` (serious, 1) on `.right-2` (the Feedback control); `label` (critical, 2) on the unit-cost boxes (`input[value="8"]` and `input[value="2.5"]` — the "Unit cost (USD)" caption is not associated); `select-name` (critical, 2) on the Basis dropdowns; `region` (moderate, 1).
- Pixel 7: the same unit-cost `label` and Basis `select-name` gaps, plus `color-contrast` (serious, 1) on `.text-muted-foreground/50` (the muted advertisement caption). Ad findings are placement-only.

People, Item, Quantity, Spare %, Minimum order and Pack of already have labels or aria-labels. The unit-cost box and the Basis select should get the same treatment.

## Storage and privacy

Guest names, supplier and ship-to fields are not collected on this form. Marker strings from the opened project were not seen in request URLs or bodies (hosts were the site, Tag Manager, ads, Product Hunt and YouTube images). sessionStorage `fdp-project-v1` holds the Event project, not the merch rows (F2).
