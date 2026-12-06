Sent: 2026-12-06 12:49 ET

# Test cases — #265 Background Noise Remover

Sent: 2026-12-06 12:47 ET

| ID | Case | Result |
|---|---|---|
| T1 | Live tier / prices | Professional, 10/day, $1 / $4.99 on the strip. Premium $3 / $9.99 not on this page. `usage.check` professional / limit 10 / allowed false. |
| T2 | Shell / filter | Own NoiseRemover + shared ffmpegEngine / operations. Light/Standard/Aggressive = `afftdn`. Voice (AI) = on-device `arnndn` / RNNoise, model GET only. Not a server denoise. gateAtDownload. |
| T3 | Drop at remain 0 | Attaches the file, no `usage.log`. `accept="audio/*"` (no video). |
| T4 | Remove Noise at remain 0 (Standard) | ffmpeg runs, toast “Noise reduced!”, ~2 dB quiet-parts line on the noisy corpus, result held back, Download gated. Remain still 0. No blob saved. No model fetch. Item (c) PASS. |
| T5 | Voice (AI) chip only | Disclaimer appears (RNNoise, speech not music). Not processed (keep-min). |
| T6 | Typo set | N/A. No typable number field; four chips only. |
| T7 | Claims vs implementation | No “studio quality.” Honest Krisp / Adobe contrast. Privacy matches (engine + optional 300 KB model, no audio uploaded). |
| T8 | Size caps | Drop zone 500 MB; engine 50 / 200 MB. |
| T9 | Print (a)/(b) | (a) Chromium leak (P1). (b) $1 PASS. |
| T10 | Quick Buy | Day Pass $1, email only, no card. |
| T11 | Locales | 6/6 200 with translated H1; title/description/chrome English. |
| T12 | YouTube | `oq6x3PDBaP8` exists, missing Voice chip, banned-word title, older About copy. |
| T13 | Blog / FAQ | Blog 200, honest, omits prices. FAQ 6 questions, honest. |
| T14 | axe / mobile | 0 axe violations. Overflow at 320 and 360. |
