Sent: 2026-12-01 14:12 ET

# F5 — P3 — Locales, mobile overflow and accessibility

## Locales

`/ar/tool/guest-list-tracker` is a 404 ("Hmm, we couldn't find that page"), while hreflang lists es, pt, fr, de, ja, hi, zh, ko, id and x-default (no `ar`). Those locale URLs return 200, but the H1, title and tagline stay in English. Chrome around the tool (category crumb, "Files never stored," trial strip, Quick Buy) is translated (for example es: "Planificación de Eventos", "Prueba: 10 usos/día").

## Mobile overflow

At 320 CSS px the scroll width was 329 px; at 360 it was 377 px. The measured culprit was a `BUTTON.inline-flex` (site chrome / Quick Buy row). At 390 px, no overflow. Phone screenshots of the list and FAQ remain readable. This is a placement wrap, not a reason to remove ads.

## Accessibility

The device matrix axe run reported:

- Desktop: `label-content-name-mismatch` (serious, 1) on `.right-2` (the Feedback control) and `region` (moderate, 1) on a hover-opacity node.
- Pixel 7: `color-contrast` (serious, 2) on the "advertisement" label of an ad slot after the tool. Ad findings are placement-only; this is not a request to remove the slot.

The page has 1 image without alt in the side probe (site chrome). Guest rows expose "Plus-ones for {name}", "Reply for {name}", "Show details" and "Remove {name}."

## Storage (also check 13)

sessionStorage `fdp-project-v1` holds the project in this tab (guest names, emails, phones, dietary notes, a pass key). localStorage holds usage and a device id, not the guest list. Old keys `fdp-GuestListTracker-guests-v1` / `nextId-v1` are migrated and removed. The privacy line, "Files never stored," and "Closing the tab erases the list" match what was observed. Network request bodies and URLs in the DOM run did not contain the marker names, emails, phones or dietary strings (hosts were the site, Tag Manager, ads and Product Hunt only).
