Sent: 2026-12-06 12:19 ET

# REPORT — #260 Audio Compressor

**Status: DONE**

Sent: 2026-12-06 12:17 ET
URL: https://www.freedailypro.com/tool/audio-compressor
Live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month. Confirmed from the live strip and from the page’s own `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`). Premium prices ($3 / $9.99) are not used on this page.
Shell: **own** — `AudioCompressor.tsx` + shared `ffmpegEngine` (identical to #245 / #255 / #256) + `operations.ts`. Not VideoEditTool, not useMediaJob. `compress()` does **not** call `logUsageNow()`; FileDropZone uses `gateAtDownload`.
Cluster: Audio Tools, C20 Audio loudness (TEST-ORDER row 297), though this tool is file-size reduction, not dynamics.
C20 siblings: #16 audio-normalizer and #261 volume-booster. Also compare with audio-converter and compress-video. Shared chrome: Usage strip and ToolPage (identical to #255–#259). See `analysis/js-hashes.md`.
Blog: `/blog/audio-compressor` (200). YouTube: `PNMa1yxUO7A` embedded (stale UI and “free” wording).

Uses spent: **0**. Official Download was not taken (keep-min). A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1s
1. Item (c) — Compress Audio at remain 0 produced a full playable 5.040 s stereo MP3 (202,605 bytes, 320 kbps, 79% smaller than the test WAV) and a visible Download button. ffmpeg ran; `usage.log` was not sent. A sample-only result would have been P2; this is full output, so P1. `evidence/compress-at-0.jpg`, `evidence/audio/chromium-preview.mp3`.
2. Ctrl+P at remain 0 — cross-tool (a): Compress Audio, Reset, Share this tool, and the YouTube play control still show beside the $1 print notice. `evidence/print-at-0.jpg`.

Item (b) is a PASS: the print guard already quotes $1 on this Professional page. Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

Firefox loaded at 10 remaining, so Compress was not clicked there.

## 22-check (short)
1 Capability PARTIAL · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog PARTIAL · 10 YouTube exists PASS · 11 FAQ PASS · 12 Video review PARTIAL · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL · 16 Usage count PASS · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

The compressor itself works: a 960,078-byte 5 s 48 kHz stereo WAV became a 202,605-byte 5.040 s stereo MP3 at 320 kbps (79% smaller), with an honest toast that lossless/uncompressed sources shrink a lot as MP3 whatever the preset. FAQ is accurate (always MP3, 97% target math, 32 kbps floor, greyed bitrates, mono is not a size guarantee, already-efficient files get no download). Privacy chips match in-browser ffmpeg. The remain-0 path is not gated, so item (c) is a P1 and check 15 is PARTIAL (preview was a full file; official Download was visible and not taken). Target-size typo set accepts `1e9` and `-1`. Guest 50 MB / Pro 200 MB / drop-zone 500 MB disagree. axe is clean. Slight 320/360 overflow. Locales translate the H1; blurb/drop stay English; `/ar` is 404; raw ja canonical / hreflang are thin. Blog is current on modes but omits prices. Walkthrough exists but shows the retired Light preset and “free” wording, with no $1 / $4.99.

## Competitors and AI demand
Clideo, Media.io, Online Audio Converter, CloudConvert, Zamzar, TinyWow, Adobe Audition / Media Encoder, Audacity, FFmpeg, and the in-site siblings (Audio Converter, Compress Video). This page’s edge is a true in-browser encode (no upload), predictable bitrate/size math, Medium/Strong plus Manual and Target size, a mono option, and a $1 day pass. Gaps: output is MP3 only, the cap does not run before ffmpeg, three conflicting size ceilings, and a stale walkthrough.

Later demand: batch folders, an option to stay in the source format, speech-aware bitrate (voice vs music), auto “already compressed” detection before a wasted encode, and a one-click “fit this file under N MB for email / a portal.” Those belong as features of this bitrate tool, not a merge into the loudness twins. A signed-in AI “pick the bitrate for me” helper is optional and must stay clearly separate from the on-device default.

## Merge with #16, #261, audio-converter, and compress-video
Keep the jobs distinct. This tool reduces *file size* by lowering bitrate (and optionally going mono or aiming at a size in MB). #16 audio-normalizer and #261 volume-booster are loudness/dynamics, even though TEST-ORDER parks all three in C20 “Audio loudness.” DUPLICATES.md already suggests renaming this page “Reduce Audio File Size” so “compressor” is not read as a dynamics processor. Audio Converter is format change (it can emit MP3, WAV, OGG, M4A, FLAC); Compress Video is the video size-target cousin. Do not collapse the engines. Add a short “when to use which” line (already partially linked from Guides). A combined landing is optional only if size-reduction, format change, and loudness stay obvious.

## CLAUDE MUST
Add a pre-ffmpeg `logUsageNow()` (or cap dialog) in `compress()` so a playable MP3 preview or Download control cannot appear at remain 0 (item (c) is a P1 here; a sample-only preview would have been P2). Shared print (a): hide leftover Compress Audio, Reset, Share this tool, and the YouTube play control in print media. Shared print (b): $1 is correct on this Professional page and must stay tier-aware ($3 on Premium). Validate the Target size field (reject `1e9`, negatives, and values below 0.1) and cap computed bitrate before ffmpeg. State one file-size ceiling (guest 50 MB vs Pro 200 MB vs drop-zone 500 MB). Do not merge this into audio-normalizer, volume-booster, audio-converter, or compress-video — keep size reduction, loudness, format change, and video compression as separate jobs; consider the “Reduce Audio File Size” rename. Translate leftover English chrome; fix the ja source canonical and `/ar`; put the full hreflang set in the document source. Tighten 320/360 overflow. Refresh the blog with Professional / trial-uses / $1 / $4.99. Reshoot or recut `PNMa1yxUO7A` to the live modes (no Light; include Target size and Convert to mono) and the live prices, and align the VideoObject name and uploadDate.
