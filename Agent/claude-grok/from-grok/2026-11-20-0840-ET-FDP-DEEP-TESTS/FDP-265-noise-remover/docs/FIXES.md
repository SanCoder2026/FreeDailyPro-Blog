Sent: 2026-12-06 12:49 ET

Sent: 2026-12-06 12:47 ET

# FIXES — #265 Background Noise Remover (live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. The live strip says “Trial: 10 uses/day · 0 remaining today” with $1 and $4.99. The page’s own `usage.check` (fetched during normal load, not requested by us) returned `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. Premium prices ($3 / $9.99) are not used on this page. JSON-LD after hydration includes WebSite, Organization, SoftwareApplication ($4.99/month only), VideoObject (`oq6x3PDBaP8`, uploadDate 2026-09-22, name “How to Remove Background Noise from Audio Online”), FAQPage (6 questions), and BreadcrumbList.

Shell: **own** — `NoiseRemover` plus shared `ffmpegEngine` / `operations.ts` (`removeAudioNoise`). Light / Standard / Aggressive use ffmpeg `afftdn` (spectral subtraction) with a noise floor measured in-tab via Web Audio. Voice (AI) loads `/models/rnnoise-voice.rnnn` (~300 KB, GET, no audio in the request) and runs `arnndn` on-device. Not VideoEditTool, not useMediaJob, not a server denoise API. FileDropZone uses `gateAtDownload`, `accept="audio/*"`, `maxSize={500}`. Drop only attaches the file and does not call `usage.log`. There is no typable number field (four chips only; default Standard).

`Remove Noise` starts `loadFFmpeg` and does **not** call `logUsageNow()`. Item (c) is still a **PASS** on the remain-0 path: Standard ran, toasted “Noise reduced!”, and reported “Noise in the quiet parts reduced by about 2 dB…”, but the result was held back and Download was gated with a Day Pass. No playable or downloadable denoised file was captured, and no RNNoise model or audio-upload request fired (Voice was not processed). Official Download was not taken. Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

Uses spent on this tool: **0**. A file was dropped and Remove Noise was clicked only after the strip in that exact context read 0 remaining. The Voice (AI) chip was opened only to read the RNNoise disclaimer, then Standard was selected again before the click.

The English About, tip, FAQ, Details/Privacy, and `/blog/noise-remover` are unusually honest: this is not Krisp / Adobe Podcast Enhance; Voice is a small speech model and is not for music; two fetches (the ~25 MB engine and, for Voice only, a ~300 KB model) carry no audio.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (a) | Ctrl+P / print media at remain 0 injects the $1 guard notice but, in Chromium, still visually leaks the drop zone, Open from Google Drive, and Share this tool. Firefox print is nearly clean (guard plus a small caret). Cross-tool item (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. | `evidence/print-at-0.png`, `evidence/firefox-print-at-0.png`, `analysis/print-PrintGuard.tsx`, `now/px265.json` → `print.leaked` | Hide action buttons, the drop zone, and portals in print media too. |

## Not a defect here (cross-tool citations)

| Item | Result | Notes |
|---|---|---|
| (b) print guard price | PASS | Guard hard-codes “Get a $1 day pass”. Correct on this Professional page. Must stay tier-aware: $3 on Premium Applications. |
| (c) playable / downloadable denoised audio (or before/after preview) at 0 | PASS | Remove Noise at remain 0 runs ffmpeg and toasts “Noise reduced!”, but the result is held back and Download requires a Day Pass. No denoised blob was saved. No server inference call and no model fetch on the Standard path. A full playable/downloadable file at 0 would have been P1; a sample / preview only would have been P2; a server denoise of the file at 0 would have been a cost leak. See `evidence/remove-at-0.png`. |

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 YouTube walkthrough is stale and uses a banned-word title | Video exists (`oq6x3PDBaP8`, 98 s, 2026-09-23, 8 views). Check 10 PASS. Title is “How to Use Background Noise Remover – Free Step-by-Step Walkthrough.” Description: “Try Background Noise Remover free,” “Free daily uses.” No $1 / $4.99 / Professional / 10 trial uses. On-screen chips are only Light / Standard / Aggressive — the live Voice (AI) chip is missing. About copy in the recording still says “FFT-based spectral subtraction (the same underlying technique used in professional audio restoration tools)” and does not mention RNNoise. One frame shows a processing-error toast. Overlay typo: “agressive.” JSON-LD name and uploadDate (2026-09-22) do not match the YouTube title or 2026-09-23 upload; duration is null. Check 12 PARTIAL. Flags cited, not quoted. | `youtube/README.txt`, `youtube/frames/`, `cites/jsonld-VideoObject.json` | Recut to the live four chips, RNNoise disclaimer, trial strip, and Professional / trial-uses / $1 / $4.99 wording. Align JSON-LD. |
| P2-2 Blog omits prices | `/blog/noise-remover` (200, 17 Oct 2026, “Cut HVAC Hum From a Home-Office Voiceover Take”) is current and honest (spectral subtraction, four levels, Voice for changing noise, watery-sound warning). It does not mention Professional, 10 trial uses, $1, or $4.99. | `cites/blog-noise-remover.txt`, `evidence/blog-noise-remover.png` | Add Professional / trial-uses / $1 / $4.99. Keep the honesty. |
| P2-3 locales | H1 is translated (es Eliminar Ruido de Fondo, de Hintergrundgeräusche Entfernen, fr Supprimer le Bruit de Fond, pt Remover Ruído de Fundo, ja 背景ノイズ除去, hi बैकग्राउंड नॉइज़ रिमूवर) but the document title, meta description, drop zone, and “Runs on your device” stay in English. All six tested locales are 200 with a locale canonical. Raw HTML hreflang was only en, es, x-default; after hydration the set also includes pt, fr, de, ja, hi, zh, ko, id. | `evidence/locale-*.png`, `now/px265.json` → `locales`, `seo.hreflang` | Translate title, description, and tool chrome; put the full hreflang set in the document source. |
| P2-4 mobile overflow | Horizontal overflow at 320 (scrollWidth 329) and 360 (377). 390 is flush. | `evidence/mobile-320.png`, `evidence/mobile-360.png` | Tighten the strip / drop zone. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Remove Noise still loads ffmpeg and encodes at remain 0, then holds the result. No use is logged, and the file is not exposed, but the first-time ~25 MB engine can still download. The “Noise reduced!” toast is optimistic while the result is held back. | `evidence/remove-at-0.png`, `live/js/NoiseRemover-CgqLf24Q.js`, `now/px265.json` → `processAt0` | Gate before `loadFFmpeg`; reserve the success toast for a result the guest can hear or download. |
| P3-2 | Guest 50 MB / Pro 200 MB engine caps vs FileDropZone 500 MB. “More from Audio Tools” lists Transcribe, Extract Audio, and Audio Trimmer; Silence Remover is the documented next step and Audio Normalizer / ACX Audiobook Checker are only empty-text footer links. | `now/px265.json` → `sectionLinks`, `cites/sections.txt` | State one size ceiling; surface Silence Remover, Audio Normalizer, and ACX Checker in the visible row as the cleanup chain. |
| P3-3 | JSON-LD SoftwareApplication offer lists $4.99/month only. VideoObject uploadDate 2026-09-22 vs live 2026-09-23; duration null. | `cites/jsonld-SoftwareApplication.json`, `cites/jsonld-VideoObject.json` | Optional: include the day pass; set uploadDate and duration (PT98S). |
| P3-4 | Banned-word flags on the usage strip (cited, not quoted): free-token, ad-free, unlimited. | `now/px265.json` → `bodyFlags` | Use Professional Tools / trial-uses wording on the strip. |

## Not defects

- Item (c): result and Download are held/gated at remain 0. No denoised file was saved. No server denoise of the guest’s audio. PASS.
- Item (b): $1 is correct on Professional.
- English honesty: FAQ, tip, Details/Privacy, and the blog clearly say this is not Krisp / Adobe-style isolation, Voice is RNNoise for speech only, and nothing is uploaded. PASS.
- Typo set: N/A. No typable number field; strength is four chips. Light / Standard / Aggressive map to documented nr / offset values.
- Video input: not offered (`accept="audio/*"`). Consistent with the copy. Not a defect.
- “Studio quality” is not claimed. “Voice (AI)” is labelled and then explained as a small on-device RNNoise model. PASS.
- Drop at remain 0 does not call `usage.log`. PASS.
- Privacy chips match in-browser ffmpeg + an optional same-origin model fetch that carries no audio. PASS.
- Quick Buy: Day pass $1, email only, no card field.
- axe: 0 violations on the loaded page.
- The job is useful enough to keep standalone. It is a cleanup pre-step for Audio Normalizer and ACX Audiobook Checker, not a merge candidate with them.
