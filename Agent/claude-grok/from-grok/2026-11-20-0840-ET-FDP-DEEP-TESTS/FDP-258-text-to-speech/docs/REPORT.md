Sent: 2026-12-06 12:08 ET

# REPORT — #258 Text to Speech

**Status: DONE**

Sent: 2026-12-06 12:07 ET
URL: https://www.freedailypro.com/tool/text-to-speech
Live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month. Confirmed from the live strip and from the page’s own `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`). No extra usage probes were made.
Cluster: Audio Tools, C18 Speech (TEST-ORDER row 295). Shell: **own** — `TextToSpeech.tsx` with `trpc.speech.voices` and `trpc.speech.synthesize`. Not Web Speech, not `ttsUtils`.
C18 sibling: #257 text-read-aloud. The tool chunks are different. Shared chrome: Usage strip, ToolPage, and slider (identical to #255–#257). See `analysis/js-hashes.md`.
Blog: `/blog/text-to-speech-api-weighted-calls-and-trial-limits-explained` (200). YouTube: none on the page (channel link only).

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1s
1. Ctrl+P at remain 0 — cross-tool (a): Create audio, Quick Buy, and Share still show beside the $1 print notice. `evidence/print-at-0.jpg`.

Item (c) is a PASS: Create audio at 0 opens the cap dialog, does not play or download audio, and does not call `speech.synthesize` (Chromium and Firefox). Item (b) is a PASS: the print guard already quotes $1 on this Professional page (it must stay tier-aware for Premium). Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

0 uses spent; `usage.log` count 0; `speech.synthesize` count 0; keep-min held. Daily pools appear IP-keyed. MP3/WAV ffprobe was not run because no blob was exposed.

## 22-check (short)
1 Capability PARTIAL · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog PARTIAL · 10 YouTube exists FAIL · 11 FAQ PASS · 12 Video review N/A · 13 Storage PASS · 14 Sharing PASS · 15 Downloads N/A · 16 Usage count PASS · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

The guest path at remain 0 behaves correctly: `logUsageNow()` sits in front of the server call, the 3,000-character cap disables Create with a clear message, and the FAQ is honest about the server step, the sibling tool, and pronunciation. Happy-path synthesis (MP3 vs WAV, duration vs text, SSML, server errors) was not run because uses were not spent. The live voice menu has 13 English voices, but How-to, Details, and the API blog still say four. The page does not claim non-English scripts. The “Runs on your device” chip is misleading on a server-TTS page. axe is clean. H1 and controls stay in English across locales; `/ar` is 404; raw ja canonical points at the English URL. Slight 320/360 overflow. There is no walkthrough. Typo set is N/A (Speed slider only; no pitch).

## Competitors and AI demand
ElevenLabs, Google Cloud TTS, Amazon Polly, Azure Speech, Murf, Play.ht, WellSaid, Speechify, NaturalReader, TTSMaker, and the #257 device-voice reader. This page’s edge is a simple MP3/WAV download, a documented in-memory server step, a 3,000-character cap with Audio Merger as the next step, and a $1 day pass. Gaps: English only, no emotion/SSML UI, no voice cloning, stale four-voice copy, and no walkthrough.

Later demand: more languages (Devanagari, Arabic, CJK) and a clearly labelled higher-quality or cloned-voice tier should live here, not on #257. Do not quietly add cloning to the current 13-voice list without saying so.

## Merge with #257
Confirm #257’s finding: **keep them separate as engines.** #257 plays text with the device’s Web Speech voices and never uploads. #258 sends text to a server and returns a downloadable MP3 or WAV. The tips and FAQ already cross-link. A single landing with “Hear now” and “Download a file” is optional UX only if both engines stay. Do not collapse this into a device-only reader, and do not advertise a file download on the read-aloud URL. Add Text Read Aloud to “More from Audio Tools” on this page.

## CLAUDE MUST
Do not regress the Create audio `logUsageNow` gate (item (c) is a PASS; a playable preview or a `speech.synthesize` call at remain 0 would be a P1 / cost leak). Keep the honest FAQ/tip/Details about the server step; replace the “Runs on your device” chip so the first screen matches that disclosure. Refresh How-to, Details, and the API blog from four voices to the live 13; keep “English voices only for now” until other languages ship. Shared print (a): hide leftover Create audio, Quick Buy, and Share in print media. Shared print (b): $1 is correct on this Professional page and must stay tier-aware ($3 on Premium). Do not merge this engine into #257 or drop either capability — a combined landing is optional only if both Hear now and Download a file remain. Translate H1, blurb, Create audio and the controls; fix the ja source canonical and `/ar`; put the full hreflang set in the document source. Tighten 320/360 overflow. Add Text Read Aloud to “More from Audio Tools.” If a YouTube walkthrough is added, it must show Professional, 10 trial uses/day, $1 / $4.99, server voices, MP3/WAV, the 3,000-character cap, and the current voice list, and it must disclose the server step. Blog posts that describe the browser tool should use Professional Tools / trial-uses wording and the live prices. Voice cloning and extra languages are later demand on this URL, not on #257.
