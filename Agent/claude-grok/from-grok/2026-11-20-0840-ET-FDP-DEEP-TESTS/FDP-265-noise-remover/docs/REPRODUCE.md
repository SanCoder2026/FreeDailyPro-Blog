Sent: 2026-12-06 12:49 ET

# REPRODUCE — #265 Background Noise Remover

Sent: 2026-12-06 12:47 ET

Base: https://www.freedailypro.com/tool/noise-remover as a guest, trial already at 0 remaining.

1. Item (a): File → Print / Ctrl+P, or emulate print media. Expect the $1 “today's trial uses are used up” notice. In Chromium, also note the drop zone, Open from Google Drive, and Share this tool still visible. Compare `evidence/print-at-0.png` vs `evidence/firefox-print-at-0.png`.
2. Item (b): the injected print sentence already names a $1 day pass (correct on Professional).
3. Item (c) / spend-no-uses: confirm the strip reads 0 remaining. Drop `corpus/tone-440hz-noisy-5s.wav`. Optionally click Voice (AI) only to read the RNNoise note, then click Standard again. Confirm 0 remaining again. Click Remove Noise — do not click Download, and do not process Voice. Expect “Noise reduced!”, a quiet-parts dB line, the hold-back sentence, and Download requiring a Day Pass. Remain stays 0; no `usage.log`; no `/models/rnnoise-voice.rnnn` request. See `evidence/remove-at-0.png`.
4. Filter honesty: About, tip, FAQ, and Details describe `afftdn`-style spectral subtraction vs on-device RNNoise, and contrast Krisp / Adobe Podcast Enhance. Privacy says the Voice model fetch carries no audio.
5. Locales: `/es|de|fr|pt|ja|hi/tool/noise-remover` — H1 translated, title still English.
6. Blog: `/blog/noise-remover` — honest four-level guide, no prices.
7. YouTube: `oq6x3PDBaP8` — title token and missing Voice chip as in `youtube/README.txt`.
8. Mobile: 320 and 360 overflow; 390 does not. axe: 0 violations on load.
