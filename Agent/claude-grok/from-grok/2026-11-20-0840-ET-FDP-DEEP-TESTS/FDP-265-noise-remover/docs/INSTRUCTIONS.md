Sent: 2026-12-06 12:49 ET

# INSTRUCTIONS — how this pack was built (#265 Background Noise Remover)

Sent: 2026-12-06 12:47 ET

Guest-only. No Admin, payment, card, or sign-in. No ads. No site changes. The usage endpoint was never called directly; only the page’s own `usage.check` / later traffic was observed. No deviceId experiments.

Scratch: `/workspace/deep/265-noise-remover-work`. Official rows from `TEST-ORDER.md` / `tools.csv`. Live HTML and JS bundles saved under `live/`. Shared engine hash matches #260–#264.

Corpus: a 5 s stereo WAV (440 Hz tone mixed with white noise). Playwright `scripts/px265.mjs` (Chromium: load, axe, print, Voice-chip disclaimer only, Remove Noise at remain 0 on Standard, sections, Quick Buy, mobile 320/360/390, locales, blog; Firefox: load + print only).

Spend-no-uses: the strip in that exact context had to read 0 remaining before drop and before Remove Noise. Official Download was not clicked. Voice (AI) was not processed (no model fetch). Uses spent: 0.

YouTube `oq6x3PDBaP8`: metadata, thumbnail, and review frames only (the mp4 is omitted from the zip). The RNNoise model URL was inspected with a HEAD request only (public static file, ~300 KB); the audio was never sent to a server.

Timestamps from `TZ=America/New_York date`.
