Sent: 2026-12-06 11:52 ET

Sent: 2026-12-06 11:50 ET

# FIXES — #256 Voice Recorder (live tier: Premium Application, 2 trial uses/day, $3 day pass, $9.99/month)

One row per defect. Evidence paths are relative to this folder. Live `usage.check` returns `tier: "premium"`, `limit` 2, `usageToday` 2, `allowed: false`. The badge and strip say “Premium application · 2 trial uses a day · $3 day pass or $9.99 a month.” This is **not a Workflow plan and is not GATED**. JSON-LD in the document source includes SoftwareApplication ($9.99/month only), VideoObject, FAQPage, BreadcrumbList, WebSite and Organization. Every fresh context, including Firefox, opened at remain 0 (IP-keyed pool). Official Download and Download as MP3 were not completed (0 uses spent; `usage.log` count 0; keep-min held).

This page is **its own shell**: `VoiceRecorder.tsx` plus shared `mediaPermissions.ts`, `MediaPermissionAlert.tsx`, and `convertAudioFormat` from the audio `operations.ts` module (MP3 only). It is not VideoEditTool and not useMediaJob. `startRecording()` does not call `logUsageNow()` or `canStartUse()`. At remain 0, Start Recording produced a playable in-page result (WebM/Opus, 440 Hz tone preserved). Item (c) is a P1 here: a playable recording result at 0. A pre-capture `logUsageNow` gate would have been a PASS.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

C17 siblings: screen-recorder, camera-capture (Professional), screenshot-tool, video-studio. This page does **not** combine those Professional Tools into a workshop. It is a focused microphone recorder that links out to Audio Converter and Audio Trimmer (and uses the shared convert helper for “Download as MP3”). Related Audio Tools on the page: Transcribe Audio to Text, Extract Audio, Audio Trimmer. Whether that depth justifies Premium (2/day, $3, $9.99) while camera-capture in the same cluster is Professional (10/day, $1, $4.99) is an owner question.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (c) | At remain 0, Start Recording still runs. After Stop, a playable `<audio>` result, Download, and Download as MP3 appear. Remain stays 0; no `usage.log`. Official Download then opens the Premium cap dialog ($9.99 / $3) and does not save a file (`logDelta` 0). Download as MP3 is also gated through `downloadBlob` → `withDownloadGate` (same dialog, `logDelta` 0). Chromium output is WebM/Opus, 48 kHz, mono; a 3.00 s take of the 440 Hz fake capture is 440 Hz. Firefox (fake-media prefs, no file capture) also produces a playable WebM/Opus result at remain 0 (2.81 s, default fake tone ≈ 1000 Hz; not byte-identical, as expected). Cross-tool item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. | `evidence/after-stop-0.jpg`, `evidence/download-at-0.jpg`, `evidence/mp3-at-0.jpg`, `evidence/audio/chromium-rec-3s.webm`, `now/px256-slim.json` → `blobClean` / `download0` / `mp3At0`, `src/VoiceRecorder.tsx` | Call `logUsageNow()` (or `canStartUse`) at the start of `startRecording()` and return if the use is not allowed. Honour `holdWhenTrialUsed` if the preview should stay visible. Do not regress the DownloadButton / `downloadBlob` caps, which already work. |
| P1-2 item (a) | Ctrl+P / print media at remain 0 injects the guard message but still leaks shell controls: Download, Download as MP3, Record Again, Save to Google Drive, Save to my cloud storage, and Share this tool. Cross-tool (a) from the same consolidated fixes and addendum. | `evidence/print-after-rec-0.jpg`, `analysis/print-guard-snippet.txt` | Hide action buttons and portals in print media too. |
| P1-3 item (b) | The print guard on this Premium page still says “Get a $1 day pass…”. The live strip and cap dialog correctly quote $3 / $9.99. Cross-tool (b) from the same documents. Same $1 hard-code was reported on #245 Video Studio. | `evidence/print-after-rec-0.jpg`, `analysis/print-guard-snippet.txt` | Make the guard tier-aware: $3 on Premium Applications, $1 on Professional Tools. |

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 YouTube is stale and uses “free” wording | `JhCXL31yaIQ` (2026-09-30, 87 s) is titled “Free Step-by-Step Walkthrough.” The description says “Try Voice Recorder free” and “Free daily uses”; a chapter is “Subscribe for the next free tool”; tags include “free online tools.” On-screen UI shows “10 free uses daily” / “10 free uses left today” (Professional 10/day, not Premium 2/day) and an older transport (Stop only; no Pause, no visible Download as MP3, no $3 / $9.99 strip). | `youtube/README.txt`, `youtube/frames/f-02.jpg`–`f-04.jpg`, `youtube/meta-slim.json` | Reshoot or rewrite: state Premium, 2 trial uses/day, $3 / $9.99; show Pause, the level bar, and Download as MP3; drop “free tool / free uses” wording. |
| P2-2 Blog wording and missing Premium prices | `/blog/free-audio-tools-voice-memos-podcast-cleanup` is 200 and does describe Voice Recorder, Extract Audio, Audio Trimmer, Noise Remover and Silence Remover, plus in-browser / no-upload privacy. It is tagged “Free Tools,” says none of this “needs a paid app,” and does not state Premium, 2 trial uses/day, $3, or $9.99. | `cites/blog-text.txt`, `evidence/blog.jpg` | Keep the tool tour; use Professional / Premium / trial-uses wording and add the live prices. |
| P2-3 locales | H1 is translated (`Grabador de Voz`, `Enregistreur Vocal`, `Sprachrekorder`, `Gravador de Voz`, `वॉइस रिकॉर्डर`, `ボイスレコーダー`). The blurb, “Start Recording,” and “Microphone” stay in English. `/ar` is 404. Raw HTML hreflang is only en/es/x-default. A raw curl of `/ja` canonicals to the English URL; after hydration the canonical is `/ja/tool/voice-recorder`. | `evidence/locale-es.jpg` and siblings | Translate blurb and controls; fix ja canonical in the document source; add `/ar` or drop it; put the full hreflang set in the document source. |
| P2-4 mobile overflow | Horizontal overflow at 320 (scrollWidth 329, +9 px) and 360 (377, +17 px). 390 is flush. Start Recording is 36 px tall. | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg` | Tighten the start card so 320 does not scroll sideways. |
| P2-5 No max duration | Nothing in the UI or source caps the take. A guest can record until the tab runs out of memory. There is no numeric field (typo set is N/A). | `src/VoiceRecorder.tsx` | Add a documented cap (and a clear warning as it is approached), or at least a running size/time notice. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Cap-dialog copy about removing a “Created with FreeDailyPro.com” mark “from your PDFs and images” is generic on an audio tool. | `evidence/download-at-0.jpg` | Mention audio output, or drop the mark sentence when it does not apply. |
| P3-2 | JSON-LD SoftwareApplication offer lists $9.99/month only, not the $3 day pass. | `cites/jsonld-SoftwareApplication.json` | Optional: include the day pass offer. |
| P3-3 | The landing “processing engine” sentence is always shown; ffmpeg is only fetched for Download as MP3, not for the MediaRecorder take itself. | live strip under the H1 | Soften the sentence, or show it when MP3 conversion starts. |

## Not defects

- Chromium + `--use-fake-device-for-media-stream` / `--use-fake-ui-for-media-stream` / `--use-file-for-fake-audio-capture` (440 Hz 48 kHz WAV): 3.00 s WebM/Opus, 48 kHz, mono, tone 440 Hz. Pause/resume: timer shows “0:03 (paused)” and does not advance during a 2 s pause; the file is 5.1 s of continuous 440 Hz (≈ 3 s + 1.5 s resume, not wall-clock 6.5 s). Level meter moved (width 3.125%); the quiet warning did not fire on a live tone.
- Official Download and Download as MP3 at 0 are correctly blocked (no file, no `usage.log`). Quick Buy Day Pass shows “Premium Day Pass, $3,” email only, no card.
- Reload mid-recording returns to Start Recording with no result (matches the FAQ: the take lives only in the tab; `beforeunload` is registered while recording).
- Denied mic (`NotAllowedError`) and no device (`NotFoundError`) show the specific `getMediaErrorMessage` copy, plus links to Audio Converter and Audio Trimmer.
- Record Again clears the result. There is no typable numeric field (typo set N/A). No in-tool trim or noise filter — those are sibling Professional Tools, and the error/FAQ paths already point at them.
- Privacy copy is accurate: nothing is uploaded; the take is in-tab until download.
- axe: 0 violations on the initial desktop load (wcag2a/aa).
- FAQ, About and the tip match the live engine (formats, pause does not insert silence, permission steps, crash/reload loss, MP3 via Audio Converter / Download as MP3).
- Firefox records a playable WebM/Opus result with fake-media prefs (default fake tone ≈ 1000 Hz). Byte parity with Chromium is not expected for MediaRecorder.
- Banned-word scan of the hydrated tool page body: no flags. (The blog tag and the YouTube title/description do flag `free-token`; cited, not quoted.)

The capture path was live-verified at remain 0 only because the item (c) gate is missing. After the gate is added, re-run a short fake-mic take with a remaining trial use. Do not spend uses on a retry while the counter-keying check is running in parallel.
