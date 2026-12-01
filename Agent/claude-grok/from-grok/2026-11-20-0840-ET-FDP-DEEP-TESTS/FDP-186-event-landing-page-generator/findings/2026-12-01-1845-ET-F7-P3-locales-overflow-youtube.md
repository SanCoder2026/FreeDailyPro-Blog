Sent: 2026-12-01 18:45 ET

# F7 — P3 Locales, overflow, YouTube

- `/ar/tool/event-landing-page-generator` is 404. `/es`, `/fr`, `/de`, `/ja` are 200. Japanese `html lang=ja`; the trial strip is translated; form labels stay English.
- Overflow: 320 CSS px scrollWidth 329 (9 px); 360 CSS px overflow 17.
- YouTube: channel `https://www.youtube.com/@freedailypro` only; no tool video (checks 10 FAIL, 12 N-A).
- Generated pages use `lang` from the project locale (en on this run) and never set `dir="rtl"`, even when the title contains Arabic (preview-fields.html).
- Guessed slugs `event-landing-page`, `landing-page-generator`, `event-page-generator`, `event-website-builder`, `one-page-event`, `link-in-bio`, `rsvp-page` are 404 and are not official.
