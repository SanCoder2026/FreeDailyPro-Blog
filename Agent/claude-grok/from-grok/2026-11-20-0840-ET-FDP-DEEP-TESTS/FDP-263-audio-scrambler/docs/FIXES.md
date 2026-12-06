Sent: 2026-12-06 12:35 ET

Sent: 2026-12-06 12:34 ET

# FIXES — #263 Audio Scrambler (live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. The live strip says “Trial: 10 uses/day · 0 remaining today” with $1 and $4.99. The page’s own `usage.check` (fetched during normal load, not requested by us) returned `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. Premium prices ($3 / $9.99) are not used on this page. JSON-LD after hydration includes WebSite, Organization, SoftwareApplication ($4.99/month only), VideoObject (`eX69XU9oBq8`, uploadDate 2026-08-22, name “How to Disguise Voice Online – Pitch Shift Audio Scrambler”), FAQPage, and BreadcrumbList.

Shell: **own** — `AudioScrambler` plus shared `ffmpegEngine` / `operations.ts` (`shiftAudioPitch`, `pitchShiftFilters`: `asetrate` + `atempo`, duration preserved). Not VideoEditTool, not useMediaJob, not Web Audio for the render (decode is ffmpeg). FileDropZone uses `gateAtDownload`, `accept="audio/*"`, `maxSize={500}`. Drop only attaches the file and does not call `usage.log` (unlike #262, where the check ran on drop). There is no typable number field (Radix slider −8 to +8, step 1, default −3).

Despite the slug “audio-scrambler,” this is a pitch-shift voice disguise, not a segment shuffle, reverse, or key-based reversible cipher. There is no unscramble path or key. The FAQ is honest: it is “a disguise, not protection,” and “anyone with the output can shift it back by the opposite amount.” The English tip matches: not forensic-grade anonymization; treat it as one layer.

`F()` (Preview 8 s / Disguise Voice) starts `loadFFmpeg` and does **not** call `logUsageNow()`. Item (c) is still a **PASS** on the remain-0 path: Disguise Voice ran ffmpeg and toasted “Voice disguised!”, but the result player was replaced by “Today's trial uses are used up, so the result is held back…,” and Download was gated with “0 remaining today Get a Day Pass to download.” No playable or downloadable disguised file was captured. Official Download was not taken (keep-min). The same hold-back happened in Firefox. Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

Uses spent on this tool: **0**. A file was dropped and Disguise Voice was clicked only after the strip in that exact context read 0 remaining (Chromium and Firefox). Preview 8 s was not clicked.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (a) | Ctrl+P / print media at remain 0 injects the $1 guard notice but still visually leaks shell controls, including Share this tool, Open from Google Drive, and the YouTube play-video control. Cross-tool item (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. | `evidence/print-at-0.jpg`, `analysis/print-PrintGuard.tsx`, `now/px263-slim.json` → `print.leaked` | Hide action buttons and portals in print media too. |

## Not a defect here (cross-tool citations)

| Item | Result | Notes |
|---|---|---|
| (b) print guard price | PASS | Guard hard-codes “Get a $1 day pass”. Correct on this Professional page. Must stay tier-aware: $3 on Premium Applications. |
| (c) playable / downloadable disguised audio at 0 | PASS | Disguise Voice at remain 0 runs ffmpeg and toasts “Voice disguised!”, but the After result is held back and Download requires a Day Pass. No disguised blob was saved. A full playable/downloadable file at 0 would have been P1; an 8-second preview only would have been P2. See `evidence/disguise-at-0.jpg`. |

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 Name vs job, and translated “encryption” | The live job is a pitch shift. Title/meta already say “Disguise a Voice” / “Pitch Shift Audio,” and the FAQ says it is not scrambled or encrypted. The H1 and slug still say “Audio Scrambler.” Localized H1s overclaim: de **Audio-Verschlüsseler** (encryptor), es **Codificador de Audio**, pt **Codificador de Áudio**. That fights the honest English FAQ. | `evidence/locale-de.jpg`, `evidence/locale-es.jpg`, `now/px263-slim.json` → `locales`, `cites/faq.txt` | Rename the H1/slug toward “Disguise a Voice” or “Pitch Shift Audio.” Translate to pitch/disguise words, never encrypt/encode. |
| P2-2 YouTube walkthrough is stale | Video exists (`eX69XU9oBq8`, 102 s). Check 10 PASS. Title is “How to Use Audio Scrambler – Free Step-by-Step Walkthrough.” Description: “Try Audio Scrambler free,” “Free daily uses,” “next free tool.” No $1 / $4.99 / Professional / 10 trial uses. On-screen presets omit Strongest Deep / Strongest High; Preview 8 s is missing; the trial strip is not shown. JSON-LD name and uploadDate (2026-08-22) do not match the live title or 2026-10-01 upload. Check 12 PARTIAL. | `youtube/README.txt`, `youtube/frames/`, `cites/jsonld-VideoObject.json` | Recut to the live presets, Preview 8 s, trial strip, and Professional / trial-uses / $1 / $4.99 wording. Align JSON-LD. |
| P2-3 Blog omits prices | `/blog/audio-scrambler` (200, 17 Oct 2026, “Disguise a Voice in a 90-Second Call Sample, and Know Its Limits”) is current and honest (not encryption, easy to reverse, words stay). It does not mention Professional, 10 trial uses, $1, or $4.99. A sibling “free audio tools” post also links here and carries a free-token flag. | `cites/blog-audio-scrambler.txt`, `evidence/blog-audio-scrambler.jpg` | Add Professional / trial-uses / $1 / $4.99. Keep the honesty. |
| P2-4 locales | H1 is translated (sometimes badly — see P2-1) but the blurb, drop zone, and “Runs on your device” stay in English. `/ar` is 404. Raw HTML hreflang is only en, es, x-default; after hydration the set includes ja, zh, ko, id (not ar). Hydrated ja canonical is `/ja/tool/audio-scrambler`. | `evidence/locale-*.jpg`, `now/px263-slim.json` → `locales` | Translate remaining chrome; fix `/ar` or drop it; put the full hreflang set in the document source. |
| P2-5 mobile overflow | Horizontal overflow at 320 (+9 px) and 360 (+17 px). 390 is flush. | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg` | Tighten the strip / drop zone. |
| P2-6 Related tools miss the obvious siblings | “More from Audio Tools” lists Transcribe, Extract Audio and Audio Trimmer. Reverse Video, Voice Recorder, Audio Normalizer, Noise Remover and Volume Booster are only empty-text footer links, alongside odd invoice links. | `evidence/sections-open.jpg`, `now/px263-slim.json` → `sectionLinks` | Put voice/pitch-adjacent tools in the visible row (and drop invoice). A one-line “this is a pitch disguise, not a reverse or a compressor.” |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Disguise Voice still loads ffmpeg and encodes at remain 0, then holds the result. No use is logged, and the file is not exposed, but the first-time ~25 MB engine can still download. The “Voice disguised!” toast is optimistic while After is held back. | `evidence/disguise-at-0.jpg`, `live/js/AudioScrambler-CwawUbAs.js`, `now/px263-slim.json` → `processAt0` | Gate before `loadFFmpeg`; reserve the success toast for a result the guest can hear or download. |
| P3-2 | Title “Disguise a Voice Online - Pitch Shift Audio” vs H1 “Audio Scrambler.” About still leads with “anonymizing” and a whistleblower example; the FAQ/tip correctly qualify it. Guest 50 MB / Pro 200 MB / drop-zone 500 MB still disagree. | `now/px263-slim.json` → `seo`, `cites/sections.txt` | Align H1 with the title; lead About with the “one layer” limit; state one size ceiling. |
| P3-3 | JSON-LD SoftwareApplication offer lists $4.99/month only. VideoObject uploadDate 2026-08-22 vs live 2026-10-01. | `cites/jsonld-SoftwareApplication.json`, `cites/jsonld-VideoObject.json` | Optional: include the day pass; fix the uploadDate. |
| P3-4 | Banned-word flags on the usage strip (cited, not quoted): free-token, ad-free, unlimited. | `now/px263-slim.json` → `bodyFlags` | Use Professional Tools / trial-uses wording on the strip. |

## Not defects

- Item (c): After result and Download are held/gated at remain 0 (Chromium and Firefox). No disguised file was saved. PASS.
- Item (b): $1 is correct on Professional.
- English honesty: FAQ, tip, Details, and the blog clearly say this is not encryption, is easy to undo, and is not forensic-grade anonymization. PASS for the English copy (the localized H1s are the defect).
- Typo set: N/A. No typable number field; gain is a bounded slider plus presets. −1 would be a valid pitch if typed, but it cannot be typed here.
- Drop at remain 0 does not call `usage.log`. PASS.
- Privacy chips match in-browser ffmpeg. Details agree (25 MB engine from a public CDN). PASS.
- Preview 8 s and disabled-at-0 behavior are correctly documented. Not clicked at remain 0 (keep-min / one process click).
- Quick Buy: Day pass $1, email only, no card field.
- axe: 0 violations on the loaded page.
- The job is useful enough to keep as a standalone pitch-shift disguise. The name is what should change, not the existence of the tool.
