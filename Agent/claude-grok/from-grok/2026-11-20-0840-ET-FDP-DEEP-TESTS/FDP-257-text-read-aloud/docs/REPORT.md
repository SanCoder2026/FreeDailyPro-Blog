Sent: 2026-12-06 12:04 ET

# REPORT — #257 Text Read Aloud

**Status: DONE**

Sent: 2026-12-06 12:01 ET
URL: https://www.freedailypro.com/tool/text-read-aloud
Live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month. Confirmed by `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`) and the live badge/strip.
Cluster: Audio Tools, C18 Speech (TEST-ORDER row 294). Shell: **own** — `TextReadAloud.tsx` + `ttsUtils.ts` (Web Speech API). Not VideoEditTool, not a file job, not #258's server TTS.
C18 sibling: #258 text-to-speech (`TextToSpeech-Cc4o9R6Z.js`). The tool chunks are different; `ttsUtils` is not shared. Shared chrome: Usage strip, ToolPage, and slider (identical to #255/#256). See `analysis/js-hashes.md`.
Blog: `/blog/free-tools-for-writers` and `/blog/reading-level-checker` (both 200). YouTube: none on the page (channel link only).

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1s
1. Ctrl+P at remain 0 — cross-tool (a): Speak, Quick Buy, and Share still show beside the $1 print notice. `evidence/print-at-0.jpg`.

Item (c) is a PASS: Speak at 0 opens the cap dialog and does not speak (Chromium and Firefox). Item (b) is a PASS: the print guard already quotes $1 on this Professional page (it must stay tier-aware for Premium). Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

0 uses spent; `usage.log` count 0; keep-min held. Daily pools appear IP-keyed.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog PARTIAL · 10 YouTube exists FAIL · 11 FAQ PASS · 12 Video review N/A · 13 Storage PASS · 14 Sharing PASS · 15 Downloads N/A · 16 Usage count PASS · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

The reader works as a device-voice speak-aloud: honest empty-voices handling, a pre-Speak `logUsageNow` gate, sentence-level highlighting, click-to-restart, edit-to-stop, and chunking aimed at Chrome's ~15 s cutoff. There is no file, no upload, and no Reset button (clearing the box stops speech). tools.csv still lists MP3;WAV, which is wrong. Headless Chromium and Firefox have 0 voices; Speak is disabled and an alert explains why. With mocked voices at remain 0, Speak is blocked. Typo set is N/A (sliders only; Home/End clamp 0.5–2). axe flags unnamed sliders and the Voice combobox. H1 and controls stay in English across locales; `/ar` is 404; raw ja canonical points at the English URL. Slight 320/360 overflow. The writers' blog names the tool but omits prices. There is no walkthrough.

## Competitors and AI demand
Browser built-in read-aloud (Edge Immersive Reader, Chrome Read Aloud, Safari Spoken Content), NaturalReader, TTSReader, Speechify, Voice Dream, Microsoft Word / Google Docs speak, and cloud TTS APIs (Amazon Polly, Google Cloud, Azure, ElevenLabs). This page's edge is on-device voices, no upload, honest “no file can be saved” copy, script-aware voice switching, and a $1 day pass. Gaps: empty voice lists in some browsers, no download (by design), sentence-only highlight, and no neural voice of its own.

Neural / consistent server voices and MP3/WAV download are already #258's job, not a missing feature on this URL. Optional later demand: when the device has no high-quality voice, offer a clear link to Text to Speech rather than silently reading poorly.

## Merge with #258
They are **not the same job** and should not be collapsed to a single engine. #257 plays text with the device's Web Speech voices and never uploads. #258 sends text to a server voice list and returns a downloadable MP3 or WAV (3,000-character cap). The tips and FAQ already cross-link. DUPLICATES.md's “one page with Play and Download” is a reasonable optional UX, but only if both engines stay: Hear now (on-device) and Download a file (server). Deleting either landing's capability would be a loss. Keep two URLs, or one landing with two clearly labelled actions, and put Text to Speech in “More from Audio Tools” on this page. Do not advertise MP3 on the read-aloud URL.

## CLAUDE MUST
Do not regress the Speak `logUsageNow` gate (item (c) is a PASS; spoken playback at 0 would be a P1). Sentence-click must stay behind an already-started session. Keep the honest no-file and no-voices copy; fix tools.csv so this URL is not listed as MP3;WAV. Shared print (a): hide leftover Speak, Quick Buy, and Share in print media. Shared print (b): $1 is correct on this Professional page and must stay tier-aware ($3 on Premium). Do not merge this engine into #258 or drop either capability — a combined landing is optional only if both Hear now and Download a file remain. Translate H1, blurb, Speak and the sliders; fix the ja source canonical and `/ar`; put the full hreflang set in the document source. Name the sliders, the Voice combobox, and the textarea. Tighten 320/360 overflow. Add Text to Speech to “More from Audio Tools.” If a YouTube walkthrough is added, it must show Professional, 10 trial uses/day, $1 / $4.99, and speak-only behaviour. Blog posts that name the tool should use Professional Tools / trial-uses wording and the live prices. Neural voices stay on #258.
