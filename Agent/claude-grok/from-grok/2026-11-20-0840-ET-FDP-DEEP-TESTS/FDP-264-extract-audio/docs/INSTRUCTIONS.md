Sent: 2026-12-06 12:43 ET

# INSTRUCTIONS — how this pack was built (#264 Extract Audio)

Sent: 2026-12-06 12:41 ET

Guest-only. No Admin, payment, card, or sign-in. No ads. No site changes. The usage endpoint was never called directly; only the page’s own `usage.check` / later traffic was observed. No deviceId experiments.

Scratch: `/workspace/deep/264-extract-audio-work`. Official rows from `TEST-ORDER.md` / `tools.csv`. Live HTML and JS bundles saved under `live/`. Shared engine hash matches #260–#263.

Corpus: a 5 s stereo AAC-in-MP4 sine-plus-color clip, and a 2 s silent MP4 (video only). Playwright `scripts/px264.mjs` (Chromium: load, axe, print, typo set, Extract Audio at remain 0, sections, Quick Buy, mobile 320/360/390, locales, pair titles; Firefox: load + print only). A second script, `scripts/px264-silent.mjs`, loaded a fresh page, confirmed 0 remaining, dropped the silent file, and did not click Extract Audio.

Spend-no-uses: the strip in that exact context had to read 0 remaining before drop and before Extract Audio. Official Download was not clicked. Uses spent: 0.

YouTube `-_jML77XmXc`: metadata, thumbnail, and review frames only (the mp4 is omitted from the zip).

Timestamps from `TZ=America/New_York date`.
