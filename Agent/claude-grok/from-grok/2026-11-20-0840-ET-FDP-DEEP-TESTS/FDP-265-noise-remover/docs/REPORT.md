Sent: 2026-12-06 12:49 ET

# REPORT — #265 Background Noise Remover

**Status: DONE**

Sent: 2026-12-06 12:47 ET
URL: https://www.freedailypro.com/tool/noise-remover
Live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month. Confirmed from the live strip and from the page’s own `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`). Premium prices ($3 / $9.99) are not used on this page.
Shell: **own** — `NoiseRemover` + shared `ffmpegEngine` / `operations.ts` (`removeAudioNoise`: `afftdn` for Light/Standard/Aggressive; on-device `arnndn` / RNNoise for Voice (AI)). Web Audio is used only to measure the floor and the quiet-part reduction. Not VideoEditTool, not useMediaJob, not a server AI denoise. FileDropZone uses `gateAtDownload`. Drop does not log a use. `Remove Noise` does not call `logUsageNow()`. At remain 0 the result is held back and Download is gated, so item (c) is a PASS. No server call processed the file.
Cluster: Audio Tools, no TEST-ORDER cluster (row 302). Part of the podcast-cleanup bundle.
Blog: `/blog/noise-remover` (200, 17 Oct 2026). YouTube: `oq6x3PDBaP8` embedded (stale UI — missing Voice (AI) — and “free” wording).

Uses spent: **0**. Official Download was not taken (keep-min). Voice (AI) was not processed (keep-min; the chip was only opened to read the disclaimer). A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1s
1. Ctrl+P at remain 0 — cross-tool (a): in Chromium, the drop zone, Open from Google Drive, and Share this tool still show beneath the $1 print notice. Firefox print is almost only the notice. `evidence/print-at-0.png`.

Item (c) is a PASS: Remove Noise at remain 0 runs ffmpeg and toasts “Noise reduced!”, but the result is held back and Download requires a Day Pass. Item (b) is a PASS: the print guard already quotes $1. Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog PARTIAL · 10 YouTube exists PASS · 11 FAQ PASS · 12 Video review PARTIAL · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL · 16 Usage count PASS · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

This is a real in-browser denoiser: `afftdn` at three documented strengths, plus an optional on-device RNNoise Voice mode, a measured-floor readout, and unusually honest copy that names Krisp / Adobe Podcast Enhance as what this is not. At remain 0 the file is gated correctly; ffmpeg still runs first (P3). No typable number field (typo set N/A). Blog is current and honest but omits prices. Walkthrough exists but predates Voice (AI) and says “free.” H1 translations exist; leftover English chrome remains. Slight 320/360 overflow. axe is clean. Worth keeping standalone as the cleanup pre-step before Audio Normalizer and ACX Audiobook Checker; do not merge those tools together.

## Competitors and AI demand
Krisp, Adobe Podcast Enhance / Enhance Speech, Auphonic, iZotope RX, Audacity Noise Reduction, NVIDIA RTX Voice / Broadcast, Lalal.ai / vocal isolation tools, ElevenLabs Voice Isolator, ffmpeg `afftdn` / `arnndn`, and RNNoise itself. In-site siblings: Audio Normalizer, Volume Booster, Silence Remover, ACX Audiobook Checker, Audio Compressor (file size). This page’s edge is a true in-browser denoise with an honest “steady floor, not a crowded room” FAQ, a measured dB line, a $1 day pass, and a Voice mode that is actually RNNoise rather than a marketing label. Gaps: the stale walkthrough, no typable nr/nf, no video-in (by design), and the cap still spends local ffmpeg work before holding the file.

Later demand: keep heavier “studio AI” isolation off this page unless it is clearly a separate, signed-in, paid AI job. A language-agnostic on-device upgrade of the RNNoise model, or a typable nr, would still fit this Professional tool. Do not silently upload audio to a server and keep calling it “in your browser.”

## Merge with #262 ACX, #16 normalizer, or an AI enhancer
Keep Background Noise Remover standalone. It is the cleanup pre-step in the podcast-cleanup bundle (next: Silence Remover), not a loudness normalizer and not an ACX spec checker. Do not merge into #16 Audio Normalizer (LUFS targets) or #262 ACX Audiobook Checker (a report / optional fix against ACX limits). Those should stay linked as the next steps after a clean pass. There is no separate “AI audio enhancer” tool to merge with; Voice (AI) is already an honest on-device mode of this page. Do not fold this into a Krisp-style product page.

## CLAUDE MUST
Do not regress the result hold-back or the Download Day-Pass gate at remain 0 (item (c) is a PASS; a playable or downloadable denoised file at 0 would be P1 if full, P2 if a sample / preview only; a server denoise of the file at 0 would be a cost leak). Do not regress the honest “not Krisp / Adobe, Voice is RNNoise for speech, nothing is uploaded” English FAQ, tip, Privacy, or blog. Optional: gate before `loadFFmpeg` and reserve “Noise reduced!” for a result the guest can hear. Shared print (a): hide leftover drop zone, Open from Google Drive, and Share this tool in print media. Shared print (b): $1 is correct on this Professional page and must stay tier-aware ($3 on Premium). Recut `oq6x3PDBaP8` to the live four chips, RNNoise disclaimer, trial strip, and Professional / trial-uses / $1 / $4.99, and align the VideoObject name, uploadDate, and duration. Add those prices to the blog. Translate leftover chrome. Tighten 320/360. State one size ceiling. Surface Silence Remover, Audio Normalizer, and ACX Checker in the visible related row. Do not merge this tool into the normalizer or the ACX checker.
