Sent: 2026-12-06 12:13 ET

Sent: 2026-12-06 12:12 ET

# FIXES — #259 Audio to Subtitles (live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. The live strip says “Trial: 10 uses/day · 0 remaining today” with $1 and $4.99. The page’s own `usage.check` (fetched during normal load, not requested by us) returned `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. JSON-LD after hydration includes SoftwareApplication ($4.99/month only), FAQPage, BreadcrumbList, WebSite and Organization. There is no VideoObject.

Shell: **own** — `AudioToSubtitles.tsx` plus an on-device English Whisper worker (`whisperCore` / `tiny.en`, cache `fdp-whisper-tiny-en-v1`) and helpers for segmentation, SRT/VTT, Word/Markdown/text. An optional server path (`serverTranscribe.ts`, `/api/ai/transcribe`) exists for “higher accuracy” (other languages, speaker labels) but stays hidden unless `/api/ai/transcribe-status` returns `available: true`. On this visit the page’s own status request returned 404, so the panel was not shown. This is not VideoEditTool and not useMediaJob.

Both `run()` (on-device) and `runServer()` call `if (!(await logUsageNow())) return;` before decode, model download, or `transcribeOnServer`. File drop uses `deferUsageLog`. Item (c) is a **PASS** on the remain-0 path: Transcribe opens the Professional cap dialog and does not start the model, does not call `/api/ai/transcribe`, and does not write a transcript or SRT/VTT. Cross-tool item (c) is cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

A note on uses: a later Firefox retry with an exact button click ran on a context that was not at the exhausted cap (the strip then showed 9 remaining). That context posted `usage.log` and decoded a 2-second test tone, then toasted “No speech found in this file.” No transcript or subtitle file was produced. That is one use spent, reported here; it is not a remain-0 leak. No further Transcribe clicks were made. `trpc.speech` / `/api/ai/transcribe` were never invoked by us.

C19 siblings: #246 subtitle-adder (Premium, burns captions into video) and #389 ai-audio-transcriber (AI Studio, sign-in, speakers and many languages). Shared chrome with recent tools: Usage strip and ToolPage (identical to #255–#258).

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (a) | Ctrl+P / print media at remain 0 injects the guard notice (“Today's trial uses are used up. Get a $1 day pass…”) but still visually leaks shell controls, including “Download model (about 100 MB) and transcribe,” Share this tool, Open from Google Drive, and Quick Buy. Cross-tool item (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. | `evidence/print-at-0.jpg`, `analysis/print-PrintGuard.tsx`, `now/px259-slim.json` → `print.leaked` | Hide action buttons and portals in print media too. |

## Not a defect here (cross-tool citations)

| Item | Result | Notes |
|---|---|---|
| (b) print guard price | PASS | `PrintGuard.tsx` hard-codes “Get a $1 day pass”. Correct on this Professional page. Must stay tier-aware: $3 on Premium Applications. |
| (c) transcript / SRT / VTT / server call at 0 | PASS | At remain 0, Transcribe opens the Professional cap dialog ($4.99 / $1). No model download, no `/api/ai/transcribe`, no `usage.log`, no transcript, no SRT/VTT, no false toast. See `evidence/transcribe-at-0-retry.jpg`. |

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 No YouTube walkthrough | No VideoObject, no embed. Channel link only. `tools.csv` has_video=n. Check 10 FAIL; check 12 N/A. | `youtube/README.txt`, `now/px259-slim.json` → `seo.youtube` | Shoot a walkthrough that matches Professional, 10 trial uses/day, $1 / $4.99, on-device English, the 60-minute cap, the live Transcribe / 100 MB model button, and SRT/VTT plus Word/Markdown/text. Use Professional Tools / trial-uses wording. |
| P2-2 Blog is stale on the button and omits prices | `/blog/make-srt-vtt-subtitles-from-audio` (200) correctly describes on-device English, the 60-minute cap, and SRT/VTT, but it still says press “Make subtitles” / “Download model … and make subtitles.” The live buttons say Transcribe / “Download model (about 100 MB) and transcribe.” The post does not mention Word or Markdown downloads, Professional, 10 trial uses/day, $1, or $4.99. | `cites/blog-make-srt-vtt-subtitles-from-audio.txt`, `evidence/blog-make-srt-vtt-subtitles-from-audio.jpg` | Update the button label; mention Word/Markdown; add Professional Tools / trial-uses wording and the live prices. |
| P2-3 locales | H1 stays in English (“Transcribe Audio to Text” — shorter than the English long H1). The blurb, drop zone, and Transcribe stay in English. Breadcrumb and the trial strip are translated. `/ar` is 404. Raw HTML hreflang is only en, es, x-default. A raw curl of `/ja` canonicals to the English URL; after hydration the canonical is `/ja/tool/audio-to-subtitles`. | `evidence/locale-es.jpg` and siblings, `evidence/locale-ar.jpg` | Translate H1, blurb and controls; fix ja canonical in the document source; add `/ar` or drop it; put the full hreflang set in the document source. |
| P2-4 mobile overflow | Horizontal overflow at 320 (scrollWidth 329, +9 px) and 360 (377, +17 px). 390 is flush. | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg` | Tighten the strip / drop zone so 320 does not scroll sideways. |
| P2-5 Related tools omit the C19 siblings | “More from Audio Tools” lists Extract Audio, Audio Trimmer and Audio Converter. Subtitle Adder and AI Audio Transcriber are only reached from the AI CTA, FAQ/Guides (an empty-text Subtitle Adder link was also found). | `evidence/sections-open.jpg`, `now/px259-slim.json` → `sectionLinks` | Add Subtitle Adder and AI Audio Transcriber where guests can see them, with a short “when to use which” line. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | The AI CTA reads “Want AI to do the finding?” which does not describe transcription. | `evidence/desktop-loaded.jpg`, `now/px259-slim.json` → `aiCta` | Reword to something like “Want speakers and more languages? Try AI Audio Transcriber (sign-in required).” |
| P3-2 | Cap-dialog copy about removing a “Created with FreeDailyPro.com” mark “from your PDFs and images” is generic on a transcript tool. | `evidence/transcribe-at-0-retry.jpg` | Mention transcripts or subtitle files, or drop the mark sentence when it does not apply. |
| P3-3 | JSON-LD SoftwareApplication offer lists $4.99/month only, not the $1 day pass. | `cites/jsonld-SoftwareApplication.json` | Optional: include the day pass offer. |
| P3-4 | Banned-word flags on the usage strip (cited, not quoted): free-token, ad-free, unlimited. | `now/px259-slim.json` → `bodyFlags` | Use Professional Tools / trial-uses wording on the strip. |

## Not defects

- Item (c): Transcribe at remain 0 is blocked (Chromium exact click). No model download, no server transcribe, no subtitle output.
- Item (b): $1 is correct on Professional.
- Typo set: N/A. No typable number fields on the guest form. Pause-gap is a select (0.8 / 1.2 / 2 / 3 s) that only appears after a transcript.
- Privacy chips match the on-device path (“Files never stored” / “Runs on your device” / “Not uploaded”). FAQ and Details agree. The hidden server path, if switched on, discloses that the file is sent once and not kept. The page’s status call was 404, so that path stayed hidden. PASS for the live path.
- Languages: on-device English only, honestly stated. Other languages are described as a signed-in higher-accuracy option that appears only when it is switched on.
- Caps: English speech, up to 60 minutes; drop-zone warning for files over 2 GB (`maxSize={2000}`). Duration and no-sound messages exist in `audioPrep.ts`. Not re-run live past the gate.
- SRT uses comma timestamps and CRLF; VTT starts with WEBVTT and uses dot milliseconds. Unit tests in `now/subtitleFormat-test.json` all passed. Live download was not taken (remain 0 / keep-min).
- File drop of a short WAV at remain 0 shows the player and the Transcribe button and does not call `usage.log` (`deferUsageLog`). PASS.
- Server option hidden on 404: intended. Do not treat the missing panel as a defect while the status route is off.
- Quick Buy: Day pass $1, email only, no card field.
- axe: 0 violations on the loaded page.
