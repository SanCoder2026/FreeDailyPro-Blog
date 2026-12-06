Sent: 2026-12-06 10:38 ET

# REPORT — #247 Add Audio to Video

**Status: DONE**

Sent: 2026-12-06 10:35 ET
URL: https://www.freedailypro.com/tool/add-audio-to-video
Live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month (not a Workflow plan; not GATED). Confirmed by `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`) and the live strip.
Cluster: Video Tools (TEST-ORDER has no cluster id). Dedicated Add Audio tool; it does not combine other Professional Tools as a Workflow. Closest sibling: #245 Video Studio (identical `audioMix-v5C6Ltkl.js` and `AudioPanel-D6upV4s_.js`). Also adjacent to Voice Recorder (FAQ), Extract Audio, Mute Video, and Audio Merger.

## P1s
1. Full playable result at remain 0 — item (c) is P1 on this tool. Make video toasts “Sound added” and shows a 2-second `<video controls>` of the finished MP4 (`holdWhenTrialUsed` does not hold; no `result-locked`). Download is gated by the Day Pass dialog and `usage.log` is not sent on Make. Repeated on mix, replace, loop/trim, formats, silent video, and Firefox. Cite `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. Evidence: `evidence/after-make-0-default.jpg`; Chromium/Firefox replace blob 51,645 bytes, sha256 `cec30fcfd3f4e51e76339e90ccfe726694d40bfc933f8802c38388f87b0859c5`.
2. Ctrl+P at remain 0 — cross-tool (a), same lists. Print-guard text appears, but Download / Save to Google Drive / cloud storage / New / Share stay visible. `evidence/print-at-0.jpg`.

Item (b) is already correct here (guard quotes $1 on a Professional page). Keep it tier-aware.

Official Download was not taken: every context, including brand-new Chromium and Firefox device ids, opened at remain 0. 0 uses spent; keep-min held. Daily pools appear IP-keyed.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PARTIAL · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog FAIL (no post; tried slugs 404) · 10 YouTube exists FAIL (no VideoObject, no embed, not in the catalog) · 11 FAQ PASS · 12 Video review N/A (no walkthrough to review) · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL · 16 Usage count PARTIAL · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL (auto-duck / in-tool VO / TTS demand) · 20 Merge PARTIAL (keep the focused landing page; it already shares AudioPanel + audioMix with #245) · 21 Useful PASS · 22 Duplicates PARTIAL.

Also P2: typo set (`1e9`→`09`, `10-20`→`020`, `49,99`→`4999`, `4.200` vs step 0.5); `videoHasAudio={null}` on silent clips; Mix short-sound notice over-states “silent”; overflow 9/17 px at 320/360; incomplete locales / hreflang. Reset PASS. axe 0. Firefox replace bytes identical to Chromium. MP3/WAV/AAC/OGG/M4A, mono, 22 kHz and 48 kHz, loop, trim, delay, fades, volume, and H.264 stream-copy all succeeded.

## Competitors and AI demand
In-browser peers include CapCut Web, Clipchamp, VEED, Canva, Kapwing, Clideo, Rekreate, EchoWave, and MiniWebtool, plus desktop NLE / ffmpeg. This page’s edge is on-device FFmpeg.wasm, H.264/HEVC picture copy, Mix and Replace, volume, fades, trim, delay, and loop, with a $1 day pass and no upload. Gaps versus CapCut-class editors: no in-tool microphone, no stock music, no multi-track timeline, no auto-duck. Sensible AI/product demand: auto-duck when mixing a voice-over over music, optional record-here (or a deeper Voice Recorder hand-off), loudness normalize, and (later) TTS or an AI music bed. Auto-transcribe belongs on #246, not here.

## CLAUDE MUST
Hold the result player and the “Sound added” toast at remain 0 (item (c) is P1 here); keep Download gated. Shared print (a): hide the action buttons too; (b) already says $1 on this Professional page — keep the guard tier-aware. Pass a real `videoHasAudio` into `AudioPanel`. Fix typo parsing on the second fields. Make the short-sound notice mode-aware. Tighten 320/360. Add a Professional-priced YouTube walkthrough if the tool stays standalone.

## Package
Zip: `/workspace/deep/zips/FDP-247-add-audio-to-video-2026-12-06.zip` (sha256 and size in the chat report after pack).
