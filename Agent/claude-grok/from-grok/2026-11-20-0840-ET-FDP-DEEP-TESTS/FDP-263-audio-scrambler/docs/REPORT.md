Sent: 2026-12-06 12:35 ET

# REPORT — #263 Audio Scrambler

**Status: DONE**

Sent: 2026-12-06 12:34 ET
URL: https://www.freedailypro.com/tool/audio-scrambler
Live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month. Confirmed from the live strip and from the page’s own `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`). Premium prices ($3 / $9.99) are not used on this page.
Shell: **own** — `AudioScrambler` + shared `ffmpegEngine` / `operations.ts` (`shiftAudioPitch`: asetrate + atempo, duration preserved). Not VideoEditTool, not useMediaJob. FileDropZone uses `gateAtDownload`. Drop does not log a use. `F()` does not call `logUsageNow()`. At remain 0 the result is held back and Download is gated, so item (c) is a PASS.
Cluster: Audio Tools, no TEST-ORDER cluster (row 300).
Blog: `/blog/audio-scrambler` (200, 17 Oct 2026). YouTube: `eX69XU9oBq8` embedded (stale UI and “free” wording).

Uses spent: **0**. Official Download and Preview 8 s were not taken (keep-min). A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1s
1. Ctrl+P at remain 0 — cross-tool (a): Share this tool, Open from Google Drive, and the YouTube play control still show beside the $1 print notice. `evidence/print-at-0.jpg`.

Item (c) is a PASS: Disguise Voice at remain 0 runs ffmpeg and toasts “Voice disguised!”, but After is held back and Download requires a Day Pass (Chromium and Firefox). Item (b) is a PASS: the print guard already quotes $1. Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog PARTIAL · 10 YouTube exists PASS · 11 FAQ PASS · 12 Video review PARTIAL · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL · 16 Usage count PASS · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

This is a pitch-shift voice disguise (−8 to +8 semitones, default −3, Preview 8 s, format preserved), not a scrambler, cipher, or key-based reversible process. English FAQ, tip, Details, and the blog are unusually honest (not encryption, easy to undo, not forensic-grade). The name “Audio Scrambler” and especially de “Audio-Verschlüsseler” / es-pt “Codificador” fight that honesty. At remain 0 the file is gated correctly; ffmpeg still runs first (P3). Typo set N/A. Blog is current and honest but omits prices. Walkthrough exists but is stale and says “free.” H1 translations exist; leftover English chrome and `/ar` 404 remain. Slight 320/360 overflow. axe is clean. Worth keeping as a standalone pitch-disguise tool; rename it.

## Competitors and AI demand
Voicemod, Audacity Change Pitch, Adobe Audition, Clideo / online voice changers, ffmpeg `asetrate`+`atempo`, and in-site Reverse Video, Voice Recorder, and Noise Remover. This page’s edge is a true in-browser pitch shift with an honest “one layer, easy to undo” FAQ, an 8-second preview, and a $1 day pass. Gaps: the “scrambler” name, no typable exact semitone box, a stale walkthrough, and the cap still spends local ffmpeg work before holding the file.

Later demand: formant-preserving shift, a typable semitone field, and an optional signed-in “stronger disguise” path (more than pitch) that is clearly labelled and is still not sold as anonymization. Do not add a fake “encryption key.”

## Merge with reverse / voice / effects tools
Keep it standalone, under a clearer name (“Disguise a Voice” or “Pitch Shift Audio”). Do not merge into Reverse Video (a video timeline reverse, not a voice disguise), Voice Recorder, Volume Booster, or Audio Compressor. Those are different jobs. A combined “voice effects” landing is optional only if pitch disguise, reverse, and record stay obvious. The German/Spanish “encrypt/encode” H1s should be fixed even if the English name stays temporarily.

## CLAUDE MUST
Do not regress the After hold-back or the Download Day-Pass gate at remain 0 (item (c) is a PASS; a playable or downloadable disguised file at 0 would be P1 if full, P2 if the 8-second preview only). Optional: gate before `loadFFmpeg` and reserve “Voice disguised!” for a result the guest can hear. Shared print (a): hide leftover Share, Open from Google Drive, and the YouTube play control in print media. Shared print (b): $1 is correct on this Professional page and must stay tier-aware ($3 on Premium). Keep the honest “not encryption, easy to undo, not forensic-grade” English FAQ; do not add a key or claim security. Rename the H1/slug away from “Scrambler”; fix de “Verschlüsseler” and es/pt “Codificador.” Do not merge into Reverse Video or other audio effects. Recut `eX69XU9oBq8` to the live presets, Preview 8 s, and Professional / trial-uses / $1 / $4.99, and align the VideoObject name and uploadDate. Add those prices to the blog. Translate leftover chrome; fix `/ar`; tighten 320/360. Surface voice-adjacent siblings in the visible related list.
