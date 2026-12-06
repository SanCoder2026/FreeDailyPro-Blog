Sent: 2026-12-06 12:43 ET

# REPRODUCE — #264 Extract Audio

Sent: 2026-12-06 12:41 ET

Base: https://www.freedailypro.com/tool/extract-audio as a guest, trial already at 0 remaining.

1. Item (a): File → Print / Ctrl+P, or emulate print media. Expect the $1 “today's trial uses are used up” notice. In Chromium, also note One / Several, the drop zone, Open from Google Drive, and Share this tool still visible. Compare `evidence/print-at-0.png` vs `evidence/firefox-print-at-0.png`.
2. Item (b): the injected print sentence already names a $1 day pass (correct on Professional).
3. Item (c) / spend-no-uses: confirm the strip reads 0 remaining. Drop `corpus/tone-440hz-5s.mp4`. Optionally tick the time range and type the typo set into Start (see `analysis/typos.md`), then clear it. Confirm 0 remaining again. Click Extract Audio — do not click Download. Expect “Audio extracted!” and the hold-back line, with Download requiring a Day Pass. Remain stays 0; no `usage.log`. See `evidence/extract-at-0.png`.
4. No-audio: at 0 remaining, drop `corpus/silent-2s.mp4` and do not click Extract Audio. Expect the red “no audio track / nothing was used from your trial” alert and a disabled Extract Audio button. See `evidence/silent-video-at-0.png`.
5. Pair titles: open `/tool/extract-audio/mp4-to-mp3` (and the other five). Note the title token called out in P2-1.
6. Locales: `/es|de|fr|pt|ja|hi/tool/extract-audio` — H1 translated, title still English.
7. Mobile: 320 and 360 overflow (~377 px); 390 does not.
8. axe: wcag2a/aa `link-in-text-block` on three “Which tool should I use?” links.
