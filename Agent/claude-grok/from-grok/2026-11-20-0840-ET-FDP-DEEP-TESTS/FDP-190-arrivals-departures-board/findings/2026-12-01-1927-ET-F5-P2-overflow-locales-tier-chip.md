Sent: 2026-12-01 19:27 ET

# F5 P2 — Mobile overflow, English-only locales, and no Professional chip

Horizontal overflow: 9 px at 320 (`scrollWidth` 329), 17 px at 360 (377), none at 390. Same widths as #188 and #189. Placement-only.

Locale prefixes `/es|/fr|/de|/pt|/ja/tool/arrivals-departures-board` return 200 with `lang` set, but the title and H1 stay English. `/tool/arrivals-departures-board/ar` is 404. YouTube is the channel `@freedailypro` only.

The hero strip does not say “Professional tool.” It shows “Trial: 10 uses/day” and two “Ads-free unlimited usage” lines for the $1 day pass and the $4.99 monthly pass (quoted as live copy, not a suggested rewrite). There is no “Part of Event Suite” chip, though the page uses the same Event project (`fdp-project-v1`) and pass-key warning as the Event packs. The cap dialog and the official blog are what actually name it a Professional Tool.

JSON-LD SoftwareApplication offer is $4.99/month, which matches the monthly pass. BreadcrumbList should be confirmed as Home / Event Planning (visible breadcrumb is that).
