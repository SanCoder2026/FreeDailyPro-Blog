Sent: 2026-12-01 17:25 ET

# F5 — Locales, overflow and video (P3)

- `/ar/tool/programme-show-day-planner` returns 404 ("Hmm, we couldn't find that page").
- `/es|/pt|/fr|/de|/ja|/hi|/zh|/ko|/id/tool/programme-show-day-planner` are 200 with the English H1 and title "Event Program & Show-Day Planner". hreflang lists those 10 locales plus x-default; no `ar`.
- Overflow: 320 CSS px scrollWidth 329 (9 px); 360 px scrollWidth 377 (17 px). Same pattern as recent Event tools.
- YouTube: only the channel link `https://www.youtube.com/@freedailypro`. No on-page walkthrough, no iframe, no VideoObject.
- Axe-core wcag2a/aa on the open page: 0 violations.
- Cue "Flag gaps longer than (minutes)" keeps `4.200` and `1e9` as typed (no digit strip). Confirm the flag threshold is parsed as a real number (`Number("1e9")` would be one billion minutes and would hide almost every gap).
