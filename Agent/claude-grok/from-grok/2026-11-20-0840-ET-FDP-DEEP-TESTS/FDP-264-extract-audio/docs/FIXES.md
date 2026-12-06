Sent: 2026-12-06 12:43 ET

Sent: 2026-12-06 12:41 ET

# FIXES — #264 Extract Audio (live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. The live strip says “Trial: 10 uses/day · 0 remaining today” with $1 and $4.99. The page’s own `usage.check` (fetched during normal load, not requested by us) returned `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. Premium prices ($3 / $9.99) are not used on this page. JSON-LD after hydration includes WebSite, Organization, SoftwareApplication ($4.99/month only), VideoObject (`-_jML77XmXc`, uploadDate 2026-10-16, name “How to Pull the Audio Out of a Video with Extract Audio | FreeDailyPro”), FAQPage (9 questions), and BreadcrumbList.

Shell: **own** — `ExtractAudio` plus shared `ffmpegEngine` / `operations.ts` (`extractAudioFromVideo`, `extractCodec`: stream-copy for “Original audio” when the codec has a plain file type, otherwise re-encode; first audio track only). Not VideoEditTool, not useMediaJob. FileDropZone uses `gateAtDownload`, `accept="video/*"`, `maxSize={500}`. Drop only attaches the file, rejects already-audio names, and sniffs the container for a missing soundtrack. It does not call `usage.log`. Extract Audio starts `loadFFmpeg` and does **not** call `logUsageNow()`.

Input (claimed/live): MP4, MOV, MKV, WebM, AVI, WMV, FLV (drop also accepts m4v, 3gp, mpg/mpeg, ogv, ts/mts/m2ts). Output: MP3 (VBR default, plus 128 / 192 kbps CBR), WAV, M4A (AAC), OGG, FLAC, or Original audio (`-c:a copy`, with an honest MP3 fallback toast). Time range is typable. Several videos come back as one ZIP. A silent video is reported on load and Extract Audio stays off.

Uses spent on this tool: **0**. A video was dropped and Extract Audio was clicked only after the strip in that exact context read 0 remaining. Official Download was not taken. A second load dropped a silent MP4 at remain 0 and did not click Extract Audio.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (a) | Ctrl+P / print media at remain 0 injects the $1 guard notice but, in Chromium, still visually leaks shell controls: One video / Several videos (ZIP), the drop zone, Open from Google Drive, and Share this tool. Firefox print is nearly clean (guard plus a small caret). Cross-tool item (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. | `evidence/print-at-0.png`, `evidence/firefox-print-at-0.png`, `analysis/print-PrintGuard.tsx`, `now/px264.json` → `print.leaked` | Hide action buttons, the drop zone, and portals in print media too. |

## Not a defect here (cross-tool citations)

| Item | Result | Notes |
|---|---|---|
| (b) print guard price | PASS | Guard hard-codes “Get a $1 day pass”. Correct on this Professional page. Must stay tier-aware: $3 on Premium Applications. |
| (c) playable / downloadable extracted audio at 0 | PASS | Extract Audio at remain 0 runs ffmpeg and toasts “Audio extracted!”, but the result is held back (“Today's trial uses are used up, so the result is held back…”) and Download requires a Day Pass. No extracted audio element was exposed and no blob was saved. A full playable/downloadable file at 0 would have been P1; a sample only would have been P2. See `evidence/extract-at-0.png`. |

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 Six pair landings use a banned-word title | `/tool/extract-audio/{mp4-to-mp3,mp4-to-wav,avi-to-mp3,mkv-to-mp3,mov-to-mp3,webm-to-mp3}` all return 200 and use the same shell, but every title is “{X} to {Y} Converter - Free, No Upload”. The parent title does not. Flags cited, not quoted. | `now/px264.json` → `pairs`, official tools.csv notes | Retitle the six pair pages without the banned token; keep “no upload” honesty in the body if needed. |
| P2-2 Locale chrome is only partly translated | H1 is translated (es Extraer Audio, de Audio Extrahieren, fr Extraire l'Audio, pt Extrair Áudio, ja 音声抽出, hi ऑडियो एक्सट्रैक्ट करें) but the document title, meta description, drop zone, One / Several, and “Runs on your device” stay in English. All six tested locales are 200 with a locale canonical. Raw HTML hreflang was only en, es, x-default; after hydration the set also includes pt, fr, de, ja, hi, zh, ko, id. | `evidence/locale-*.png`, `now/px264.json` → `locales`, `seo.hreflang` | Translate title, description, and tool chrome; put the full hreflang set in the document source. |
| P2-3 YouTube drop-zone copy is stale | Video exists (`-_jML77XmXc`, 71 s, 2026-10-16). Check 10 PASS. Title and “10 trial usages every day” match the live job. A ~5 s frame still shows “Large files (over 5 GB)…” on the drop zone; the live page says 500 MB. JSON-LD name and uploadDate match. duration is null. | `youtube/README.txt`, `youtube/frames/t05.jpg`, `cites/jsonld-VideoObject.json` | Recut or patch that line to the live ceiling, and add duration to VideoObject. |
| P2-4 mobile overflow and axe | Horizontal overflow at 320 (scrollWidth 377) and 360 (377). 390 is flush. axe-core wcag2a/aa: 1 serious rule, `link-in-text-block`, 3 nodes (Audio Converter, Audio Trimmer, Universal File Converter in “Which tool should I use?”). | `evidence/mobile-320.png`, `evidence/mobile-360.png`, `now/px264.json` → `axe`, `mobile` | Tighten the strip / drop zone; give those in-paragraph links a non-color cue. |
| P2-5 FAQ first answer undersells formats | Q1 says the output is “a standalone MP3 file.” Q3 correctly lists MP3, WAV, M4A, OGG, FLAC, and Original audio, including bitrates. The first answer will mislead a guest who only reads the top. | `cites/faq.txt` | Lead Q1 with the format menu, and mention MP3 as the default. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Extract Audio still loads ffmpeg and encodes at remain 0, then holds the result. No use is logged, and the file is not exposed, but the first-time ~25 MB engine can still download. The “Audio extracted!” toast is optimistic while the result is held back. | `evidence/extract-at-0.png`, `live/js/ExtractAudio-Cv4StyT9.js`, `now/px264.json` → `processAt0` | Gate before `loadFFmpeg`; reserve the success toast for a result the guest can hear or download. |
| P3-2 | Guest 50 MB / Pro 200 MB engine caps vs FileDropZone 500 MB vs a YouTube frame that still says 5 GB. “Which tool should I use?” and “More from Audio Tools” already point at Audio Converter and Audio Trimmer; Mute Video is only an empty-text footer link. | `analysis/size-caps.md`, `cites/sections.txt`, `now/px264.json` → `sectionLinks` | State one size ceiling; surface Mute Video next to Extract Audio. |
| P3-3 | JSON-LD SoftwareApplication offer lists $4.99/month only. VideoObject has no duration. | `cites/jsonld-SoftwareApplication.json`, `cites/jsonld-VideoObject.json` | Optional: include the day pass; set duration to PT71S. |
| P3-4 | Banned-word flags on the usage strip (cited, not quoted): free-token, ad-free, unlimited. Time fields accept `1e9`, `10-20`, and `49,99` as numeric prefixes via `parseFloat` and only then fail as past-end, rather than as “not a time.” | `now/px264.json` → `bodyFlags`, `processAt0.typos`, `analysis/typos.md` | Use Professional Tools / trial-uses wording on the strip. Reject non-time strings before parseFloat prefixing. |

## Not defects

- Item (c): result and Download are held/gated at remain 0. No extracted file was saved. PASS.
- Item (b): $1 is correct on Professional.
- No-audio path (live): a silent 2 s MP4 at remain 0 shows “This video has no audio track. There is nothing to extract. Nothing was used from your trial.”, Extract Audio is disabled, and no `usage.log` fires. PASS. See `evidence/silent-video-at-0.png`.
- Stream-copy honesty: “Original audio (no re-encode, instant)” and the fallback-to-MP3 notice are documented in the FAQ, Details, and `extractCodec`. PASS.
- Typo set was run on Start/End (no `type="number"` fields). Invalid values did not crash the tool and were not committed. Notes only, see P3-4.
- Drop at remain 0 does not call `usage.log`. PASS.
- Privacy chips match in-browser ffmpeg. Details agree (25 MB engine from a public CDN). PASS.
- Quick Buy: Day pass $1, email only, no card field.
- The job is useful enough to keep standalone. The six pair landings should stay as format-specific routes of this tool, with titles cleaned up (P2-1).
