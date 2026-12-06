Sent: 2026-12-06 11:52 ET

# REPORT — #256 Voice Recorder

**Status: DONE**

Sent: 2026-12-06 11:50 ET
URL: https://www.freedailypro.com/tool/voice-recorder
Live tier: Premium Application, 2 trial uses/day, $3 day pass, $9.99/month. Confirmed by `usage.check` (`tier: "premium"`, `limit` 2, `usageToday` 2, `allowed: false`) and the live badge/strip. **Not a Workflow plan; not GATED.**
Cluster: Audio Tools, C17 Capture / recording (TEST-ORDER row 293). Shell: **own** — `VoiceRecorder.tsx` (MediaRecorder) + shared `mediaPermissions` / `convertAudioFormat`. Not VideoEditTool, not useMediaJob. No pre-capture `logUsageNow` gate.
C17 siblings: screen-recorder, camera-capture (Professional), screenshot-tool, video-studio. This page does not combine those tools into a workshop. It is a focused mic recorder that links out to Audio Converter and Audio Trimmer (MP3 conversion uses the shared audio `operations.ts` helper). Related on the page: Transcribe Audio to Text, Extract Audio, Audio Trimmer. Whether that depth justifies Premium while camera-capture in the same cluster is Professional is an owner question.
Blog: `/blog/free-audio-tools-voice-memos-podcast-cleanup` (200). YouTube: `JhCXL31yaIQ`.

JS hashes: `ffmpegEngine-DH91Xnxx.js` is IDENTICAL to #245 (C17) and #255 (`cb51f891…e89ae8`). `UsageAndUpgradeStrip-B8cemqQF.js` and `ToolPage-CA7fde-K.js` are IDENTICAL to #255 (newer than #245). See `analysis/js-hashes.md`.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1s
1. Item (c) — playable recording at remain 0 (WebM/Opus preview, Download and Download as MP3 shown). Remain stays 0. Official Download and MP3 are then correctly blocked. Cross-tool item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. `startRecording()` has no `logUsageNow()`.
2. Ctrl+P at remain 0 — cross-tool (a): Download, MP3, Record Again, Drive, cloud and Share leak. `evidence/print-after-rec-0.jpg`.
3. Print guard still quotes $1 on this Premium page — cross-tool (b). It should quote $3. Same hard-code as #245.

Official Download and MP3 were not taken; 0 uses spent; `usage.log` count 0; keep-min held. Daily pools appear IP-keyed. A parallel counter-keying check was running; no uses were spent here.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog PARTIAL · 10 YouTube exists PASS · 11 FAQ PASS · 12 Video review FAIL · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL · 16 Usage count PARTIAL · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

The recorder itself works well under fake devices. Chromium captures a 3.00 s WebM/Opus 48 kHz mono file with the 440 Hz test tone intact. Pause/resume stops the timer and does not insert silence (5.1 s file after a 2 s pause, continuous 440 Hz). The level meter moves. Download and Download as MP3 are correctly gated at 0. Denied and no-device paths show the specific messages and point at Converter and Trimmer. A mid-recording reload discards the take, as the FAQ says. Firefox also produces a playable WebM/Opus result (default fake tone ≈ 1000 Hz; not byte-identical). axe 0. H1 is translated; blurb and Start Recording are not. Slight 320/360 overflow. There is no max duration and no in-tool trim or noise filter (siblings cover those). The blog exists but is tagged “Free Tools” and omits Premium prices. The walkthrough still shows “10 free uses daily” and has no $3 / $9.99.

## Competitors and AI demand
Voice Memos, Windows Voice Recorder, Audacity, Online Voice Recorder / 123apps, Vocaroo, Rev, Otter, Descript. This page’s edge is on-device capture, honest format cascade, pause without a silence gap, MP3 conversion without a second upload, and a $3 day pass. Gaps: no max length, no in-page trim or noise clean-up, no transcription. Sensible later demand: send the take to Noise Remover, Audio Trimmer, or Transcribe / AI Audio Transcriber — keep those as linked steps rather than folding everything into this landing. Do not merge this only into #245 Video Studio; C17 inputs (mic / screen / camera / screenshot) should stay distinct. Camera-capture remaining Professional while this is Premium is the owner question on tier, not a merge.

## CLAUDE MUST
Item (c) is a P1 here: `startRecording()` must call `logUsageNow()` (or `canStartUse`) before the MediaRecorder starts and return if the use is not allowed. Honour `holdWhenTrialUsed` if the preview should stay visible. Do not regress the DownloadButton / `downloadBlob` caps, which already block official Download and Download as MP3 at 0. Shared print (a): hide the leftover action buttons. Shared print (b): the guard still says $1 — it must quote $3 on Premium and stay tier-aware. Reshoot the YouTube walkthrough (drop “free uses / free tool”; show 2 trial uses/day, $3 / $9.99, Pause, the level bar, and Download as MP3 — the current video still shows 10 free uses). Fix the blog tag and add Premium prices. Translate the blurb and Start Recording; fix ja canonicals. Tighten 320/360 overflow. Add a documented max recording length. Keep the dedicated landing; do not fold it only into Video Studio. Transcription and noise removal are later / sibling demand, not required for the core record-and-download job. Whether Premium is justified versus camera-capture (Professional, same cluster) is an owner question.
