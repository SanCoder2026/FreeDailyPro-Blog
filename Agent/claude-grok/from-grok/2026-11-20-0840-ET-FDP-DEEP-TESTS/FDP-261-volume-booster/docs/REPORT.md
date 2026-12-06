Sent: 2026-12-06 12:25 ET

# REPORT — #261 Volume Booster

**Status: DONE**

Sent: 2026-12-06 12:24 ET
URL: https://www.freedailypro.com/tool/volume-booster
Live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month. Confirmed from the live strip and from the page’s own `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`). Premium prices ($3 / $9.99) are not used on this page.
Shell: **own** — `VolumeBooster.tsx` + shared `ffmpegEngine` and `operations.ts` (identical to #260). Not VideoEditTool, not useMediaJob. The process function does **not** call `logUsageNow()`; FileDropZone uses `gateAtDownload`. At remain 0 the After result is held back and Download is gated, so item (c) is a PASS.
Cluster: Audio Tools, C20 Audio loudness (TEST-ORDER row 298).
C20 siblings: #16 audio-normalizer (LUFS) and #260 audio-compressor (file size). Shared chrome: Usage strip and ToolPage (identical to #255–#260). See `analysis/js-hashes.md`.
Blog: `/blog/volume-booster` is 404. YouTube: `YV065aRRkRs` embedded (largely current; drop-zone “5 GB” and “audio file” are stale).

Uses spent: **0**. Official Download was not taken (keep-min). A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1s
1. Ctrl+P at remain 0 — cross-tool (a): Change volume, Reset, and Share this tool still show beside the $1 print notice. `evidence/print-at-0.jpg`.

Item (c) is a PASS on the remain-0 path: Change volume runs ffmpeg and toasts “Volume changed,” but After is held back and Download requires a Day Pass. No playable or downloadable boosted file was exposed (Chromium and Firefox). Item (b) is a PASS: the print guard already quotes $1 on this Professional page. Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog FAIL · 10 YouTube exists PASS · 11 FAQ PASS · 12 Video review PARTIAL · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL · 16 Usage count PASS · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

The booster works and is honest: a −33.1 dB 5 s stereo test tone at +6 dB was predicted at −27.1 dB with “no clipping,” and the after readout was −27.1 dB. The limiter copy (−0.3 dB) matches the ffmpeg `alimiter` filter. FAQ, How-to, and the Normalizer CTA explain the job clearly. At remain 0 the After player and Download are gated, so guests do not get the boosted file (item (c) PASS); ffmpeg still runs first (P3). There is no typable dB field (chips + bounded slider; typo set N/A). No blog. Walkthrough is mostly current but still shows a 5 GB / audio-only drop zone. H1 stays English across locales; `/ar` is 404. Slight 320/360 overflow. axe is clean. Visible related tools omit the C20 siblings.

## Competitors and AI demand
Audacity, Adobe Audition / Premiere, ffmpeg `volume` / `alimiter`, Clideo, Media.io, MP3Louder, and the in-site siblings (Audio Volume Normalizer, Background Noise Remover). This page’s edge is a true in-browser gain, a live headroom readout, an optional limiter, format-preserving output (including video picture), and a $1 day pass. Gaps: no blog, no typable exact dB box, and the cap still spends local ffmpeg work before holding the file.

Later demand: a typable dB field (with validation), batch folders, a “boost to just under clipping” one-click, and a closer hand-off to noise removal then normalize. Those stay features of this simple gain tool, not a reason to fold it into the LUFS normalizer. A signed-in AI “how loud should this be?” helper is optional and must stay clearly separate from the on-device default.

## Merge with #16 and #260
Keep the three C20 jobs distinct. This tool applies a number of dB the user chooses, with an optional limiter and a before/after peak. #16 audio-normalizer measures the file and aims at a LUFS target (podcast / Spotify / EBU). #260 audio-compressor reduces *file size*, not loudness — DUPLICATES.md already warns that “compressor” is easy to misread as dynamics. DUPLICATES also suggests that volume-booster might be a subset of the normalizer. It is a simpler job, not the same job: “make this 6 dB louder” is not “hit −14 LUFS.” Do not merge them. Keep the FAQ’s when-to-use line and put both siblings in the visible related row. A combined landing is optional only if dB gain, LUFS normalize, and size reduction stay obvious.

## CLAUDE MUST
Do not regress the After hold-back or the Download Day-Pass gate at remain 0 (item (c) is a PASS; a playable or downloadable boosted file at 0 would be P1 if full, P2 if sample only). Optional hardening: run the cap check before `loadFFmpeg` so the engine is not downloaded or run when uses are already gone, and reserve the “Volume changed” toast for a result the guest can hear. Shared print (a): hide leftover Change volume, Reset, and Share this tool in print media. Shared print (b): $1 is correct on this Professional page and must stay tier-aware ($3 on Premium). Do not merge this into #16 Audio Volume Normalizer or #260 Audio Compressor — keep user-chosen dB gain, LUFS normalize, and file-size reduction as three jobs; surface Normalizer and Compressor in the visible related list. Publish a Volume Booster blog with Professional / trial-uses / $1 / $4.99. Translate H1, blurb and controls; fix `/ar` and put the full hreflang set in the document source. Tighten 320/360 overflow. Recut the walkthrough drop-zone shot (audio or video, live size ceiling, “trial uses”).
