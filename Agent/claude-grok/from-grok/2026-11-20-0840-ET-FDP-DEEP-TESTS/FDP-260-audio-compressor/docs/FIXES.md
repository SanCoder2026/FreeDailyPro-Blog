Sent: 2026-12-06 12:19 ET

Sent: 2026-12-06 12:17 ET

# FIXES — #260 Audio Compressor (live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. The live strip says “Trial: 10 uses/day · 0 remaining today” with $1 and $4.99. The page’s own `usage.check` (fetched during normal load, not requested by us) returned `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. Premium prices ($3 / $9.99) are not used on this page. JSON-LD after hydration includes WebSite, Organization, SoftwareApplication ($4.99/month only), VideoObject (`PNMa1yxUO7A`, uploadDate 2026-08-22), FAQPage, and BreadcrumbList.

Shell: **own** — `AudioCompressor.tsx` plus shared `ffmpegEngine` (hash identical to #245 / #255 / #256: `cb51f891…e89ae8`) and `operations.ts` (`compressAudioToBitrate`, `calculateTargetBitrateKbps`, `MIN_BITRATE_KBPS=32`). Not VideoEditTool and not useMediaJob. FileDropZone uses `gateAtDownload` and `accept="audio/*"` with `maxSize={500}`. Output is always MP3. Modes: Medium (code 25% of source size; chip says about 25–30% smaller), Strong (50%), Manual Bitrate (slider/chips 32–256, greyed at or above the measured source bitrate), and Target size (typable `input type="number"` min 0.1 step 0.5, presets 2/5/10/25 MB). Optional Convert to mono.

`compress()` starts `loadFFmpeg` and does **not** call `logUsageNow()`. Item (c) is a **P1**: at remain 0, the exact “Compress Audio” button produced a full playable 5.040 s stereo MP3 preview (202,605 bytes, 320 kbps, sha256 `0c7da8d677d2b900dddb8342ce16fb803497d3c877637caf8e0ab908faf45c8f`) and a visible Download control. A success toast reported “Reduced by 79%.” ffmpeg assets were fetched; `usage.log` was not sent; the strip stayed at 0 remaining. Official Download was not taken (keep-min). Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

Uses spent on this tool: **0**. Compress was clicked only in the Chromium context after the strip was confirmed at 0 remaining. Firefox loaded at “10 remaining today,” so Compress was not clicked there.

C20 siblings: #16 audio-normalizer and #261 volume-booster (loudness). This page is file-size reduction, not dynamics. Related links also point at audio-converter and compress-video. Shared chrome: Usage strip and ToolPage (identical to #255–#259).

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (c) | At remain 0, Compress Audio runs in-browser ffmpeg and returns a full playable/downloadable MP3 preview (5.040 s stereo, 202,605 bytes, 79% smaller than the 960,078-byte test WAV) plus a visible Download button. `compress()` has no `logUsageNow()` gate. `usage.log` was not observed. Official Download was not taken. Cross-tool item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. A sample-only preview would have been P2; this is a full-length result, so P1. | `evidence/compress-at-0.jpg`, `evidence/audio/chromium-preview.mp3`, `now/px260-slim.json` → `compressAt0`, `src/AudioCompressor.tsx` `compress()` | Call `logUsageNow()` (or the cap dialog) BEFORE `loadFFmpeg` / `compressAudioToBitrate`, and do not attach a playable result or Download control when remain is 0. |
| P1-2 item (a) | Ctrl+P / print media at remain 0 injects the guard notice (“Today's trial uses are used up. Get a $1 day pass…”) but still visually leaks shell controls, including “Compress Audio,” Reset, Share this tool, and the YouTube play-video control. Cross-tool item (a) from the same two cite files. | `evidence/print-at-0.jpg`, `analysis/print-PrintGuard.tsx`, `now/px260-slim.json` → `print.leaked` | Hide action buttons and portals in print media too. |

## Not a defect here (cross-tool citations)

| Item | Result | Notes |
|---|---|---|
| (b) print guard price | PASS | `PrintGuard.tsx` hard-codes “Get a $1 day pass”. Correct on this Professional page. Must stay tier-aware: $3 on Premium Applications. |
| Firefox Compress | Not run | Firefox strip read “10 remaining today.” Compress was not clicked (spend-no-uses rule). This is not a remain-0 result. |

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 YouTube walkthrough is stale | Video exists and is embedded (`PNMa1yxUO7A`, 105 s). Check 10 PASS. Title is “How to Use Audio Compressor – Free Step-by-Step Walkthrough.” Description: “Try Audio Compressor free,” “Free daily uses,” “next free tool.” No $1 / $4.99 / Professional / 10 trial uses. On-screen UI still shows Light (10%) / Medium (25%) / Strong (50%) / Manual Bitrate; live UI dropped Light and added Target size and Convert to mono. About copy in the video still cites 10%/25%/50%. Trial strip is not shown. JSON-LD VideoObject name and uploadDate (2026-08-22) do not match the live title or the 2026-10-01 upload. Check 12 PARTIAL. | `youtube/README.txt`, `youtube/meta-slim.json`, `youtube/frames/`, `cites/jsonld-VideoObject.json` | Reshoot or recut to the live modes, trial strip, and Professional / trial-uses / $1 / $4.99 wording. Align JSON-LD name and uploadDate. |
| P2-2 Blog omits prices | `/blog/audio-compressor` (200) is otherwise current (Medium/Strong, Manual, Target size, 97% math, 32 kbps floor, mono does not halve size). It does not mention Professional, 10 trial uses/day, $1, or $4.99. | `cites/blog-audio-compressor.txt`, `evidence/blog-audio-compressor.jpg` | Add Professional Tools / trial-uses wording and the live prices. |
| P2-3 locales | H1 is translated (es Compresor de Audio, fr Compresseur Audio, de Audio-Kompressor, pt Compressor de Áudio, hi ऑडियो कंप्रेसर, ja 音声圧縮). Blurb, drop zone, and some chips stay in English (ja still shows “Runs on your device,” “Drop an audio file to compress”). `/ar` is 404. Raw HTML hreflang is only en, es, x-default; after hydration the set includes ja, zh, ko, id (not ar). A raw curl of `/ja` previously canonicalised to the English URL; after hydration the canonical is `/ja/tool/audio-compressor`. | `evidence/locale-es.jpg` and siblings, `evidence/locale-ar.jpg`, `now/px260-slim.json` → `locales` | Translate remaining chrome; fix ja canonical in the document source; add `/ar` or drop it; put the full hreflang set in the document source. |
| P2-4 mobile overflow | Horizontal overflow at 320 (scrollWidth 329, +9 px) and 360 (377, +17 px). 390 is flush. | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg` | Tighten the strip / drop zone so 320 does not scroll sideways. |
| P2-5 Target size typo set | The MB field accepts `4.200`, `1e9`, `-1`, and `7.5`. `10-20` and `49,99` are rejected by the browser `type=number` fill (native setter left the field empty). `parseFloat("1e9")` is 1e9; `compress()` has no upper bound on computed kbps (`Math.max(32, floor(...))` only). `-1` would later fail the `tb > 0` check with “Enter a target size in MB,” but it is still accepted in the box despite `min="0.1"`. Typo values were not sent to Compress. | `now/px260-slim.json` → `typo`, `src/AudioCompressor.tsx` | Reject scientific notation, negatives, and huge values in the UI; cap the computed bitrate (and the MB field) before ffmpeg. |
| P2-6 File-size cap copy vs code | Guest `checkFileSize` is 50 MB (`FREE_MAX_BYTES`); Pro is 200 MB. The drop zone uses `maxSize={500}` and the page warns “Large files (over 500 MB) may take longer or run out of browser memory.” Three different ceilings. | `src/ffmpegEngine.ts`, `src/AudioCompressor.tsx`, `evidence/desktop-loaded.jpg` | State the guest 50 MB / paid 200 MB limits on the drop zone, or raise the code to match the 500 MB warning — do not leave three numbers. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Medium chip says “about 25-30% smaller”; `PERCENT_TARGETS.medium` is exactly `0.75` (25%). How-to copy mentions Medium, Strong, and manual bitrate but not Target size. | `src/AudioCompressor.tsx`, `evidence/after-drop.jpg` | Align the chip with the constant, and mention Target size in How-to. |
| P3-2 | `calculateTargetBitrateKbps` has no 320 kbps (or other) upper clamp. On a 960,078-byte 5 s WAV, Medium requested ~1,142 kbps; libmp3lame emitted 320 kbps (202,605 bytes, 79% smaller). The toast correctly explained that a lossless/uncompressed source becomes much smaller as MP3 whatever the preset. | `evidence/audio/chromium-preview.mp3`, `now/px260-slim.json` → `previewBlob` / `compressAt0.toasts` | Clamp the requested bitrate to the MP3 range the Manual chips already use (32–256, or 320 if 320 is intended). |
| P3-3 | JSON-LD SoftwareApplication offer lists $4.99/month only, not the $1 day pass. VideoObject uploadDate 2026-08-22 vs live 2026-10-01. | `cites/jsonld-SoftwareApplication.json`, `cites/jsonld-VideoObject.json` | Optional: include the day pass offer; fix the uploadDate. |
| P3-4 | Banned-word flags on the usage strip (cited, not quoted): free-token, ad-free, unlimited. | `now/px260-slim.json` → `bodyFlags` | Use Professional Tools / trial-uses wording on the strip. |
| P3-5 | Cluster C20 is labelled “Audio loudness,” but this tool reduces file size. DUPLICATES.md already suggests renaming it “Reduce Audio File Size” so “compressor” is not read as dynamics processing. | official/tools-csv-row, TEST-ORDER / DUPLICATES | Rename, or move it out of the loudness cluster, and keep a one-line “when to use which” vs normalizer, volume booster, and audio converter. |

## Not defects

- Item (b): $1 is correct on Professional.
- Privacy chips (“Files never stored” / “Runs on your device”) match the in-browser ffmpeg path. FAQ agrees: the audio never leaves the device. PASS.
- Output is always MP3, honestly stated in the FAQ. PASS.
- “Already well compressed” / no download when the re-encoded MP3 would not be smaller: present in source and FAQ. Not hit with the uncompressed WAV. PASS (copy).
- Convert to mono does not by itself halve size: FAQ is honest.
- Target size uses 97% of the requested MB and floors at 32 kbps: source and FAQ agree. Typo values were not processed.
- Claimed vs actual on the test WAV: Medium is not a 25% cut of a lossless file; the toast disclosed a 79% MP3 saving and why. PASS for this file.
- Input accept is `audio/*`. The 960,078-byte 48 kHz stereo WAV attached and compressed. Guest 50 MB cap is well above this file.
- File drop at remain 0 does not call `usage.log`. PASS.
- Quick Buy: Day pass $1, email only, no card field.
- axe: 0 violations on the loaded page.
- Related tools already include compress-video, audio-converter, audio-normalizer, and volume-booster.
- Firefox at 10 remaining was left untouched; no use was spent.
