Sent: 2026-12-06 12:13 ET

# REPORT — #259 Audio to Subtitles

**Status: DONE**

Sent: 2026-12-06 12:12 ET
URL: https://www.freedailypro.com/tool/audio-to-subtitles
Live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month. Confirmed from the live strip and from the page’s own `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`). Premium prices ($3 / $9.99) are not used on this page.
Shell: **own** — `AudioToSubtitles.tsx` with an on-device English Whisper (`tiny.en`) worker. Optional server transcription (`/api/ai/transcribe`) is hidden while `/api/ai/transcribe-status` returns 404. Not VideoEditTool, not useMediaJob. `logUsageNow()` runs BEFORE decode, model download, and any server transcribe call.
Cluster: Audio Tools, C19 Transcription and subtitles (TEST-ORDER row 296).
C19 siblings: #246 subtitle-adder (Premium, burn-in) and #389 ai-audio-transcriber (AI Studio). Shared chrome: Usage strip and ToolPage (identical to #255–#258). See `analysis/js-hashes.md`.
Blog: `/blog/make-srt-vtt-subtitles-from-audio` (200). YouTube: none on the page (channel link only).

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1s
1. Ctrl+P at remain 0 — cross-tool (a): “Download model (about 100 MB) and transcribe,” Share, Open from Google Drive, and Quick Buy still show beside the $1 print notice. `evidence/print-at-0.jpg`.

Item (c) is a PASS on the remain-0 path: Transcribe opens the cap dialog and does not start the model, does not call `/api/ai/transcribe`, and does not expose a transcript or SRT/VTT. Item (b) is a PASS: the print guard already quotes $1 on this Professional page. Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

One use was spent in a later Firefox retry that was not at the exhausted cap (strip then showed 9 remaining); the tone file produced “No speech found,” not a transcript. The Chromium remain-0 path did not log a use. Keep-min held (no official SRT/VTT/Word download).

## 22-check (short)
1 Capability PARTIAL · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog PARTIAL · 10 YouTube exists FAIL · 11 FAQ PASS · 12 Video review N/A · 13 Storage PASS · 14 Sharing PASS · 15 Downloads N/A · 16 Usage count PASS · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

The guest remain-0 path is gated correctly, the on-device privacy copy is consistent, English-only is honest, and the 60-minute / 2 GB limits are stated. Happy-path transcription quality (real speech → SRT/VTT timing) was not taken through at remain 0. SRT/VTT formatters unit-test cleanly (comma+CRLF vs WEBVTT+dots). The blog still says “Make subtitles” and omits Word/Markdown and prices. axe is clean. H1 and controls stay in English across locales; `/ar` is 404; raw ja canonical points at the English URL. Slight 320/360 overflow. There is no walkthrough. The AI CTA (“do the finding”) is awkward. Typo set is N/A.

## Competitors and AI demand
Otter, Descript, Rev, Sonix, Happy Scribe, Whisper / MacWhisper, YouTube auto-captions, Adobe Premiere captions, and the C19 siblings (Subtitle Adder, AI Audio Transcriber). This page’s edge is a true on-device English model, no upload, SRT/VTT plus Word/Markdown/text, in-page edit, and a $1 day pass. Gaps: English only on device, no reliable speakers without the hidden AI path, a small model that will mishear names, and no walkthrough.

Later demand: when the status route is on, keep the signed-in higher-accuracy path clearly labelled as a send-to-server AI option (38+ languages, real speakers). Do not quietly replace the on-device default with an upload. Voice-to-subtitle quality and more languages belong on the AI twin or the optional server panel, not by breaking the “not uploaded” promise.

## Merge with #246 and #389
Keep the three jobs distinct, as DUPLICATES.md already suggests. #259 transcribes on-device to text/SRT/VTT (Professional). #246 subtitle-adder burns existing captions into a video (Premium, different job). #389 ai-audio-transcriber is the signed-in AI twin (speakers, many languages). Do not merge this into Subtitle Adder or replace it with the AI tool. Add a short “when to use which” line and put both siblings in a visible related list. A combined landing is optional only if the three actions stay obvious.

## CLAUDE MUST
Do not regress the Transcribe `logUsageNow` gate (item (c) is a PASS on remain 0; a transcript, SRT/VTT preview, or a `/api/ai/transcribe` call at remain 0 would be a P1 / cost leak). Keep the gate in front of the 100 MB model download as well as the hidden server path. Keep the honest on-device / not-uploaded copy for the default path; if higher accuracy is switched on, the send-to-server disclosure must stay visible. Shared print (a): hide leftover Transcribe / Download model, Share, Open from Google Drive, and Quick Buy in print media. Shared print (b): $1 is correct on this Professional page and must stay tier-aware ($3 on Premium). Do not merge this into #246 Subtitle Adder or #389 AI Audio Transcriber — keep on-device transcribe, burn-in, and signed-in AI as three jobs. Translate H1, blurb and controls; fix the ja source canonical and `/ar`; put the full hreflang set in the document source. Tighten 320/360 overflow. Refresh the blog from “Make subtitles” to the live Transcribe label, and add Word/Markdown plus Professional / trial-uses / $1 / $4.99. If a YouTube walkthrough is added, it must show that same live UI and pricing. Reword “Want AI to do the finding?” and surface the two C19 siblings with a clear when-to-use line.
