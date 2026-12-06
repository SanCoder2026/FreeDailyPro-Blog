Sent: 2026-12-06 12:54 ET

# INSTRUCTIONS — how this pack was built (#266 Ringtone Maker)

Sent: 2026-12-06 12:53 ET

Guest-only. No Admin, payment, card, or sign-in. No ads. No site changes. The usage endpoint was never called directly; only the page’s own `usage.check` / later traffic was observed. No deviceId experiments.

Scratch: `/workspace/deep/266-ringtone-maker-work`. Official rows from `TEST-ORDER.md` / `tools.csv`. Live HTML and JS bundles saved under `live/`. Shared engine hash matches #260–#265.

Corpus: a 70 s mono MP3 (440 Hz sine) so the 60 s cap and the start-slider max (70 − 30 = 40) can be seen. Playwright `scripts/px266.mjs` (Chromium: load, axe, print, drop at remain 0, Android then iPhone length menus, Play selection, Make ringtone at remain 0, sections, Quick Buy, mobile 320/360/390, locales, blog; Firefox: load + print only).

Spend-no-uses: the strip in that exact context had to read 0 remaining before drop and before Make ringtone. Official Download was not clicked. Play selection is local HTML audio only. Uses spent: 0.

YouTube `VEb2v517ry0`: metadata, thumbnail, and review frames only (the mp4 is omitted from the zip).

Timestamps from `TZ=America/New_York date`.
