Sent: 2026-12-06 12:25 ET

Sent: 2026-12-06 12:24 ET

# FIXES — #261 Volume Booster (live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. The live strip says “Trial: 10 uses/day · 0 remaining today” with $1 and $4.99. The page’s own `usage.check` (fetched during normal load, not requested by us) returned `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. Premium prices ($3 / $9.99) are not used on this page. JSON-LD after hydration includes WebSite, Organization, SoftwareApplication ($4.99/month only), VideoObject (`YV065aRRkRs`, uploadDate 2026-10-16, name matches the live title), FAQPage, and BreadcrumbList.

Shell: **own** — `VolumeBooster.tsx` plus shared `ffmpegEngine` and `operations.ts` (both byte-identical to #260; ffmpegEngine hash also matches #245 / #255 / #256). Not VideoEditTool and not useMediaJob. FileDropZone uses `gateAtDownload`, `accept="audio/*,video/*"`, `maxSize={500}`. Default gain +6 dB (limiter on). Chips +3 / +6 / +10 / +15 / +20. Slider range −20 to +30 dB, step 1 (no typable number field). Output keeps the source format (WAV stays WAV; video keeps its picture). Process button label: “Change volume.”

The process function starts `loadFFmpeg` and does **not** call `logUsageNow()`. Item (c) is still a **PASS** on the remain-0 path: after Change volume, ffmpeg runs and a “Volume changed” toast appears, but the After player is replaced by “Today's trial uses are used up, so the result is held back…,” and Download is gated with “0 remaining today Get a Day Pass to download.” No playable or downloadable boosted file was exposed. The Before player still plays the original (byte-identical to the corpus WAV). Official Download was not taken (keep-min). Peak math was honest: source −33.1 dB, +6 dB predicted −27.1 dB, reported after −27.1 dB, “no clipping.” Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

Uses spent on this tool: **0**. Change volume was clicked only after the strip in that exact context read 0 remaining (Chromium and Firefox both were at 0). Neither context posted `usage.log`.

C20 siblings: #16 audio-normalizer (LUFS targets) and #260 audio-compressor (file size, not dynamics). This page is a user-chosen dB gain with an optional limiter. Shared chrome: Usage strip and ToolPage (identical to #255–#260).

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (a) | Ctrl+P / print media at remain 0 injects the guard notice (“Today's trial uses are used up. Get a $1 day pass…”) but still visually leaks shell controls, including “Change volume,” Reset, and Share this tool. Cross-tool item (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. | `evidence/print-at-0.jpg`, `analysis/print-PrintGuard.tsx`, `now/px261-slim.json` → `print.leaked` | Hide action buttons and portals in print media too. |

## Not a defect here (cross-tool citations)

| Item | Result | Notes |
|---|---|---|
| (b) print guard price | PASS | `PrintGuard.tsx` hard-codes “Get a $1 day pass”. Correct on this Professional page. Must stay tier-aware: $3 on Premium Applications. |
| (c) playable / downloadable boosted audio at 0 | PASS | Change volume at remain 0 runs ffmpeg and toasts “Volume changed,” but the After result is held back and Download is gated (“Get a Day Pass to download”). No boosted blob was exposed. The only saved audio is the original Before player (`evidence/audio/before-original.wav`, same sha256 as the corpus file). A full playable After or an ungated Download at 0 would have been P1; a sample would have been P2. |

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 No blog post | `/blog/volume-booster` is 404 (“Post Not Found”). `tools.csv` already lists 0 posts. Check 9 FAIL. A sibling post `/blog/audio-normalizer` (200) exists and mentions loudness, but it is not a Volume Booster guide and omits prices. | `evidence/blog-volume-booster.jpg`, `cites/blog-volume-booster.txt`, `now/px261-slim.json` → `blogs` | Publish a post that covers the live dB chips, limiter, peak preview, format-preserving output, Professional / trial-uses wording, and $1 / $4.99. |
| P2-2 locales | H1 stays English (“Volume Booster”) in es, fr, de, pt, hi, and ja. Blurb, drop zone, and “Change volume” stay in English. Breadcrumb and the trial strip are partly translated (ja: 音声ツール, 本日残り0回). `/ar` is 404. Raw HTML hreflang is only en, es, x-default; after hydration the set includes ja, zh, ko, id (not ar). After hydration the ja canonical is `/ja/tool/volume-booster`. | `evidence/locale-es.jpg` and siblings, `evidence/locale-ar.jpg`, `now/px261-slim.json` → `locales` | Translate H1, blurb and controls; add `/ar` or drop it; put the full hreflang set in the document source. |
| P2-3 mobile overflow | Horizontal overflow at 320 (scrollWidth 329, +9 px) and 360 (377, +17 px). 390 is flush. | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg` | Tighten the strip / drop zone so 320 does not scroll sideways. |
| P2-4 Related tools omit the C20 siblings | “More from Audio Tools” lists Transcribe Audio to Text, Extract Audio and Audio Trimmer. Audio Volume Normalizer and Audio Compressor are only reached from Details / the post-result “Continue with Audio Volume Normalizer” button and from empty-text footer links. | `evidence/sections-open.jpg`, `evidence/change-at-0.jpg`, `now/px261-slim.json` → `sectionLinks` | Put Audio Volume Normalizer and Audio Compressor in the visible related row, with a short “when to use which” line (the FAQ already explains booster vs normalizer). |
| P2-5 YouTube drop-zone copy is stale | Walkthrough UI, prices, and limiter are otherwise current. An early frame still says “Drop an audio file” and “Large files (over 5 GB)…”. Live accept is `audio/*,video/*` and the live warning is over 500 MB. Description says “10 trial usages every day.” Check 12 PARTIAL. | `youtube/README.txt`, `youtube/frames/f-06.jpg`, `youtube/meta-slim.json` | Recut the drop-zone shot to “audio or video” and the live size ceiling; prefer “trial uses.” |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Change volume still loads ffmpeg and encodes at remain 0, then holds the result. No use is logged, and the boosted file is not exposed, but the first-time ~25 MB engine can still download and the machine still works. Prefer a cap check before `loadFFmpeg`. The “Volume changed” toast at 0 is slightly optimistic while After is held back. | `evidence/change-at-0.jpg`, `src` / `live/js/VolumeBooster-C-GHBvAV.js` process function, `now/px261-slim.json` → `changeAt0` | Gate before `loadFFmpeg`; reserve the success toast for a result the guest can actually hear or download. |
| P3-2 | File-size ceilings disagree: guest `checkFileSize` 50 MB, Pro 200 MB, drop zone `maxSize={500}` and “over 500 MB.” The walkthrough still says 5 GB. | `src/ffmpegEngine.ts`, `live/js/VolumeBooster-C-GHBvAV.js`, `youtube/frames/f-06.jpg` | State one guest / paid ceiling on the drop zone and in the video. |
| P3-3 | JSON-LD SoftwareApplication offer lists $4.99/month only, not the $1 day pass. | `cites/jsonld-SoftwareApplication.json` | Optional: include the day pass offer. |
| P3-4 | Banned-word flags on the usage strip (cited, not quoted): free-token, ad-free, unlimited. | `now/px261-slim.json` → `bodyFlags` | Use Professional Tools / trial-uses wording on the strip. |
| P3-5 | Details still says “Drop an audio file,” while How-to and the live drop zone accept audio or video. | `cites/sections.txt` | Mention video in Details too. |

## Not defects

- Item (c): After result and Download are held/gated at remain 0 (Chromium and Firefox). No boosted file was saved. PASS.
- Item (b): $1 is correct on Professional.
- Typo set: N/A. There is no typable number field. Gain is chips (+3 to +20) plus a bounded range slider (−20 to +30, step 1). −1 dB would be a valid quieter gain if typed, but it cannot be typed here.
- Limiter / clipping honesty: on the −33.1 dB test tone, +6 dB predicted −27.1 dB, “no clipping,” and the after readout was −27.1 dB. FAQ and the −0.3 dB limiter copy match `normalizeFilter` / `alimiter`. PASS.
- Format: FAQ “MP3 stays MP3, WAV stays WAV” matches the source (audio uses the format map; video keeps picture and container). Not re-downloaded at remain 0.
- Privacy chips (“Files never stored” / “Runs on your device”) match in-browser ffmpeg. FAQ and Details agree (25 MB engine from a public CDN). PASS.
- File drop at remain 0 does not call `usage.log`. PASS.
- Quick Buy: Day pass $1, email only, no card field.
- axe: 0 violations on the loaded page.
- FAQ (5) accurately covers starting gains, the limiter, noise lift, booster vs normalizer, and format keeping. PASS.
- YouTube exists and is largely current (prices and live controls appear on screen). Upload date matches JSON-LD.
