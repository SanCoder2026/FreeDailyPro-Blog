Sent: 2026-12-06 12:04 ET

Sent: 2026-12-06 12:01 ET

# FIXES — #257 Text Read Aloud (live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. Live `usage.check` returns `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. The badge and strip say “Trial: 10 uses/day · 0 remaining today” with $1 and $4.99. JSON-LD in the document source includes SoftwareApplication ($4.99/month only), FAQPage, BreadcrumbList, WebSite and Organization. There is no VideoObject. Every fresh context, including Firefox, opened at remain 0 (IP-keyed pool). Speak was tested at remain 0 and did not start speech (`logUsageNow` returned false; `usage.log` count 0; keep-min held). No uses were spent.

This page is **its own shell**: `TextReadAloud.tsx` plus `ttsUtils.ts` (Web Speech API / `speechSynthesis`). It is not VideoEditTool, not a file job, and not #258's server TTS. Speak calls `startAt(0, true)`, which runs `const allowed = await logUsageNow(); if (!allowed) return;` before `speechSynthesis.speak`. Sentence-click uses `startAt(i, false)` but the sentence panel only renders while `speaking && chunks.length > 1`, so it is not a first-use bypass. Item (c) is a **PASS** on this page: spoken playback at 0 would have been output exposed; the live gate blocked it. Cross-tool item (c) is cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

C18 sibling: #258 text-to-speech. The two bundles are different (see `analysis/js-hashes.md`). #257 does not share `ttsUtils` or `speechSynthesis` with #258. #258 uses `trpc.speech.synthesize` and downloads MP3/WAV. Shared chrome only: `UsageAndUpgradeStrip-B8cemqQF.js`, `ToolPage-CA7fde-K.js`, and `slider-CxXLf5bh.js` (identical to #255/#256).

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (a) | Ctrl+P / print media at remain 0 injects the guard notice (“Today's trial uses are used up. Get a $1 day pass…”) but still visually leaks shell controls: Speak, both Quick Buy buttons, and Share this tool. Cross-tool item (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. | `evidence/print-at-0.jpg`, `analysis/print-guard-snippet.txt`, `now/px257-slim.json` → `print.leaked` | Hide action buttons and portals in print media too (visibility on `body *` is not enough for these controls). |

## Not a defect here (cross-tool citations)

| Item | Result | Notes |
|---|---|---|
| (b) print guard price | PASS | `PrintGuard.tsx` hard-codes “Get a $1 day pass”. That is correct on this Professional page. It must stay tier-aware: $3 on Premium Applications (same hard-code was P1 on #245 and #256). |
| (c) spoken output at 0 | PASS | Speak at remain 0 opens the Professional cap dialog ($4.99 / $1), does not speak, does not open the sentence reader, and does not call `usage.log`. Same in Firefox with mocked voices. No false success toast. |

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 No YouTube walkthrough | No VideoObject, no embed. Hydrated page links only the channel `https://www.youtube.com/@freedailypro`. `tools.csv` has_video=n. Check 10 FAIL; check 12 N/A. | `youtube/README.txt`, `now/px257-slim.json` → `seo.youtube` | Shoot a walkthrough that matches Professional, 10 trial uses/day, $1 / $4.99, speak-only (no MP3), and the empty-voices message. Use Professional Tools / trial-uses wording. |
| P2-2 tools.csv output is stale | The catalog lists output as MP3;WAV and mentions save. Live is speak-only and the FAQ/tip honestly say no file can be captured from this API; they point to Text to Speech. `ai_absorb_class` is `gated:unsure`. | `official/tools-csv-row.txt`, `cites/faq.txt` | Change output to none / speak-only. Do not advertise a download on this URL. |
| P2-3 locales | H1 stays “Text Read Aloud” in es/fr/de/pt/hi/ja. The blurb, Speak, Voice, Speed, Pitch and Volume stay in English. Breadcrumb and the trial strip are translated. `/ar` is 404. Raw HTML hreflang is only en, es, x-default. A raw curl of `/ja` canonicals to the English URL; after hydration the canonical is `/ja/tool/text-read-aloud`. | `evidence/locale-es.jpg` and siblings, `evidence/locale-ar.jpg` | Translate H1, blurb and controls; fix ja canonical in the document source; add `/ar` or drop it; put the full hreflang set in the document source. |
| P2-4 mobile overflow | Horizontal overflow at 320 (scrollWidth 329, +9 px) and 360 (377, +17 px). 390 is flush. Speak is 36 px tall. | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg` | Tighten the strip / slider grid so 320 does not scroll sideways. |
| P2-5 axe | After voices are present: aria-input-field-name ×3 serious (Speed, Pitch, Volume sliders have no accessible name) and button-name ×1 critical (Voice combobox has no accessible name). The textarea also has no `aria-label` (sibling #258 already labels its box). Probe on the empty-voices load also reported color-contrast ×1 serious. | `now/px257-slim.json` → `axe`, `now/probe.json` | Add `aria-label` (or associate the existing Label) on the three sliders, the Voice trigger, and the textarea. |
| P2-6 Blog omits prices | `/blog/free-tools-for-writers` (200) names Text Read Aloud as a listen-back step for long-form work, with no Professional / trial-uses / $1 / $4.99 wording. `/blog/reading-level-checker` (200) is linked from the page but does not name this tool; it mentions “10 trial usages a day” in a generic platform line. | `cites/blog-free-tools-for-writers.txt`, `cites/blog-reading-level-checker.txt`, `evidence/blog-free-tools-for-writers.jpg` | Keep the listen-back tour; use Professional Tools / trial-uses wording and add the live prices where the tool is named. |
| P2-7 Related tools omit Text to Speech | “More from Audio Tools” lists Transcribe Audio to Text, Extract Audio, and Audio Trimmer. Text to Speech is only reached from the tip, FAQ, and Guides (an empty-text link was also found). | `evidence/sections-open.jpg`, `now/px257-slim.json` → `sectionLinks` | Add Text to Speech to “More from Audio Tools” so the download sibling is visible without opening Guides. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Cap-dialog copy about removing a “Created with FreeDailyPro.com” mark “from your PDFs and images” is generic on a speak-only tool. | `evidence/speak-at-0.jpg` | Drop the mark sentence when this page has no file output, or say it applies on tools that download a file. |
| P3-2 | JSON-LD SoftwareApplication offer lists $4.99/month only, not the $1 day pass. | `cites/jsonld-SoftwareApplication.json` | Optional: include the day pass offer. |
| P3-3 | Banned-word flags on the usage strip (cited, not quoted): free-token, ad-free, unlimited. | `now/px257-slim.json` → `bodyFlags` | Use Professional Tools / trial-uses wording on the strip. |

## Not defects

- Item (c): Speak at 0 is blocked in Chromium and Firefox (mocked voices, real `usage.check` / no `usage.log`). See P1 table note.
- Item (b): $1 is correct on Professional.
- Typo set (4.200, 1e9, 10-20, 49,99, -1, 7.5): N/A. Speed/Pitch/Volume are Radix sliders (0.5–2 step 0.1; volume 0–1 step 0.05). Keyboard Home/End clamp to 0.5 and 2. No typable number box. File/URL/PDF input is not offered (N/A). There is no Reset button; clearing the textarea stops speech (confirmed).
- Headless Chromium and Firefox report 0 Web Speech voices. The UI shows `data-testid="tts-no-voices"` and disables Speak. Honest.
- No audio download (no MediaRecorder capture, no server TTS). FAQ and tip are honest and point at #258.
- Privacy: on-device voices, no upload. Landing chips: “Files never stored” / “Runs on your device.”
- Chunking: `splitIntoChunks(text, maxLen=200)` plus abbreviation rejoining exists to avoid Chrome's ~15 s cutoff. Unit tests in `now/ttsUtils-test.json` all passed (sentences, “Dr. Smith” / “p.m.”, long-run-on split, Devanagari/Arabic/CJK/Hangul, voice pick). Live reader listed 13 sentence chunks on a long mixed-script paste; highlighting is sentence-level, not word-level; click-to-restart and edit-to-stop work. Pause / Resume / Stop swap correctly when speech is allowed (usage bypassed locally only; no real `usage.log`).
- Quick Buy: Day pass $1, email only, no card field.
