Sent: 2026-12-06 12:43 ET

# REPORT — #264 Extract Audio

**Status: DONE**

Sent: 2026-12-06 12:41 ET
URL: https://www.freedailypro.com/tool/extract-audio
Live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month. Confirmed from the live strip and from the page’s own `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`). Premium prices ($3 / $9.99) are not used on this page.
Shell: **own** — `ExtractAudio` + shared `ffmpegEngine` / `operations.ts` (`extractAudioFromVideo`, stream-copy or re-encode). Not VideoEditTool, not useMediaJob. FileDropZone uses `gateAtDownload`. Drop does not log a use. Extract Audio does not call `logUsageNow()`. At remain 0 the result is held back and Download is gated, so item (c) is a PASS.
Cluster: Audio Tools, no TEST-ORDER cluster (row 301). Six pair landings hang off this slug.
Blog: two guides linked from the page (`/blog/make-srt-vtt-subtitles-from-audio`, `/blog/remove-audio-track-from-video-file`); official map notes +14 inbound posts. YouTube: `-_jML77XmXc` embedded (mostly current; drop-zone “5 GB” line is stale).

Uses spent: **0**. Official Download was not taken (keep-min). A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1s
1. Ctrl+P at remain 0 — cross-tool (a): in Chromium, One / Several, the drop zone, Open from Google Drive, and Share this tool still show beneath the $1 print notice. Firefox print is almost only the notice. `evidence/print-at-0.png`.

Item (c) is a PASS: Extract Audio at remain 0 runs ffmpeg and toasts “Audio extracted!”, but the result is held back and Download requires a Day Pass. Item (b) is a PASS: the print guard already quotes $1. Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog PARTIAL · 10 YouTube exists PASS · 11 FAQ PASS · 12 Video review PARTIAL · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL · 16 Usage count PASS · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

This is a real in-browser “take the soundtrack out of a video” tool: many inputs, MP3/WAV/M4A/OGG/FLAC plus honest stream-copy, typable time range, ZIP batch, and a live no-audio path that spends no trial use. At remain 0 the file is gated correctly; ffmpeg still runs first (P3). The typo set was applied to Start/End (text `parseMinSec`, no number inputs). Six pair landings are the same shell with a banned-word title. Locale H1s exist; title, description, and chrome stay in English. YouTube exists and is mostly current except a stale 5 GB drop-zone line. Slight 320/360 overflow. One axe serious rule on in-paragraph links. Worth keeping standalone; do not merge into Audio Converter or Mute Video.

## Competitors and AI demand
VLC, HandBrake, ffmpeg `-vn`, CloudConvert, Convertio, Online-Convert, Clideo, Kapwing, ezgif, FreeConvert, iMovie, and Premiere. In-site siblings: Audio Converter (already-audio files), Mute Video (keep the picture, drop the sound), Audio Trimmer (cut after extract). This page’s edge is a true in-browser extract with an honest Original-audio copy/fallback, a no-audio path that does not spend a use, typable time range, a ZIP batch, and a $1 day pass. Gaps: size-cap disagreement, pair-page titles, leftover English chrome, and the cap still spends local ffmpeg work before holding the file.

Later demand is not really “AI”: a language/track picker when a file has more than one soundtrack, clearer .mov codec recovery, and a pre-ffmpeg cap so a used-up trial does not fetch the 25 MB engine. Do not sell “stem separation” or “vocal isolate” on this page unless that job is actually built.

## Merge with video-to-mp3 / audio-converter / mute-video
Keep Extract Audio standalone. There is no separate `video-to-mp3` tool; the six pair landings already are this shell with a target format pre-chosen, and should stay as routes of #264 (after the titles are cleaned up). Do not merge into Audio Converter (it rejects video and is for files that are already audio) or Mute Video (the inverse job: keep the picture). A short “which tool should I use?” line already exists and should also name Mute Video in the visible related row.

## CLAUDE MUST
Do not regress the result hold-back or the Download Day-Pass gate at remain 0 (item (c) is a PASS; a playable or downloadable extracted file at 0 would be P1 if full, P2 if a sample only). Do not regress the silent-video path (message + Extract Audio disabled + no use). Optional: gate before `loadFFmpeg` and reserve “Audio extracted!” for a result the guest can hear. Shared print (a): hide leftover One/Several, drop zone, Open from Google Drive, and Share this tool in print media. Shared print (b): $1 is correct on this Professional page and must stay tier-aware ($3 on Premium). Retitle the six pair landings without the banned token. Translate leftover title/chrome. Patch the YouTube drop-zone “5 GB” line and add VideoObject duration. Align one size ceiling (50 / 200 vs 500). Fix FAQ Q1 so it lists the format menu, not only MP3. Tighten 320/360 and the in-paragraph links. Surface Mute Video beside Extract Audio. Do not merge this tool into Audio Converter or Mute Video.
