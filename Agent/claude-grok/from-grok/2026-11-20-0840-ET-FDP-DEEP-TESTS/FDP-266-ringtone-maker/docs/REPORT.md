Sent: 2026-12-06 12:54 ET

# REPORT — #266 Ringtone Maker

**Status: DONE**

Sent: 2026-12-06 12:53 ET
URL: https://www.freedailypro.com/tool/ringtone-maker
Live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month. Confirmed from the live strip and from the page’s own `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`). Premium prices ($3 / $9.99) are not used on this page.
Shell: **own** — `RingtoneMaker` + shared `ffmpegEngine` / `operations.ts` (`trimAudioSegment` with fades). Not VideoEditTool, not useMediaJob. FileDropZone uses `gateAtDownload`. Drop does not log a use. `Make ringtone` does not call `logUsageNow()`. At remain 0 Download is Day-Pass gated, so item (c) is a PASS.
Cluster: Audio Tools, no TEST-ORDER cluster (row 303).
Blog: `/blog/cut-iphone-or-android-ringtone-from-song` (200, 24 Oct 2026). YouTube: `VEb2v517ry0` embedded (honest title and “10 trial usages”; About still says 40 seconds).

Uses spent: **0**. Official Download was not taken (keep-min). Play selection was used after drop (local audio only). A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1s
1. Ctrl+P at remain 0 — cross-tool (a): in Chromium, the drop zone, Open from Google Drive, and Share this tool still show beneath the $1 print notice. Firefox print is almost only the notice. `evidence/print-at-0.png`.

Item (c) is a PASS: Make ringtone at remain 0 runs ffmpeg and toasts “Ringtone ready”, but Download M4R requires a Day Pass and no ringtone blob was saved. Item (b) is a PASS: the print guard already quotes $1. Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog PARTIAL · 10 YouTube exists PASS · 11 FAQ PASS · 12 Video review PARTIAL · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL · 16 Usage count PASS · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

This is a real in-browser ringtone cutter: iPhone M4R and Android MP3, a 60-second cap with honest Finder / GarageBand install steps, fades, Play selection, and an optional louder checkbox. At remain 0 the file is gated correctly; ffmpeg still runs first (P3). The typo set is N/A (no typable start/end/fade). Limitations still say 30 seconds; the walkthrough About still says 40 seconds and shows a stale 20 s Android length. Blog is current on the 1-minute cap but omits prices. Locale H1s are not translated at all. Slight 320/360 overflow. axe is clean. Worth keeping standalone beside Audio Trimmer and Extract Audio, not merged into them.

## Competitors and AI demand
GarageBand, Apple Finder / Apple Devices, Zedge, MP3Cut / 123apps, Clideo, Online-Convert, Audacity, and in-site Audio Trimmer and Extract Audio. This page’s edge is a true in-browser M4R + MP3 cut with fades, a waveform, Play selection, honest “we do not install it on the phone” copy, and a $1 day pass. Gaps: the stale 30 s / 40 s copy, no typable exact start, no OGG (not claimed), and the cap still spends local ffmpeg work before gating Download.

Later demand is not really “AI.” An optional “suggest a hook” helper would need to be clearly labelled and still on-device. Do not add a fake one-tap “install on iPhone” button.

## Merge with audio trimmer / cutter and extract-audio
Keep Ringtone Maker standalone. Audio Trimmer is the general typable start/end cut (and its official blurb still mentions “30-second ringtones,” which should be updated). Extract Audio pulls a soundtrack out of a video; this tool starts from audio and writes a phone-ready M4R or MP3 with install steps. Those two should stay linked, as they already are in the related row. There is no separate “audio cutter” tool. Do not fold the ringtone-specific format and install job into Trimmer.

## CLAUDE MUST
Do not regress the Day-Pass Download gate at remain 0 (item (c) is a PASS; a playable or downloadable ringtone at 0 would be P1 if full, P2 if a sample only). Do not regress the honest “does not install on the phone / Finder / Apple Devices / GarageBand” copy. Fix Limitations so it says 1 minute, not 30 seconds. Recut or patch `VEb2v517ry0` so About is no longer “40 seconds” and the length menu matches the live presets; add VideoObject duration. Add Professional / trial-uses / $1 / $4.99 to the blog. Translate H1 and leftover chrome (every tested locale still has the English H1). Optional: gate before `loadFFmpeg` and reserve “Ringtone ready” for a result the guest can hear. Shared print (a): hide leftover drop zone, Open from Google Drive, and Share this tool. Shared print (b): $1 is correct on this Professional page and must stay tier-aware ($3 on Premium). Tighten 320/360. State one size ceiling. Do not merge this tool into Audio Trimmer or Extract Audio. Update Audio Trimmer’s “30-second ringtones” blurb if it is still live.
