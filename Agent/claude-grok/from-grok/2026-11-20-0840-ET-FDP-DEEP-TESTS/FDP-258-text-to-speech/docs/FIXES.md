Sent: 2026-12-06 12:08 ET

Sent: 2026-12-06 12:07 ET

# FIXES — #258 Text to Speech (live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. The live strip says “Trial: 10 uses/day · 0 remaining today” with $1 and $4.99. The page’s own `usage.check` (fetched during normal load, not requested by us) returned `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. JSON-LD after hydration includes SoftwareApplication ($4.99/month only), FAQPage, BreadcrumbList, WebSite and Organization. There is no VideoObject. Every fresh context, including Firefox, opened at remain 0 (IP-keyed pool). Create audio at remain 0 did not start synthesis, did not show a player or download, and did not call `speech.synthesize` or `usage.log`. No uses were spent. `trpc.speech.synthesize` was never invoked by us; we only watched the page’s own requests.

This page is **its own shell**: `TextToSpeech.tsx` plus `trpc.speech.voices` / `trpc.speech.synthesize`. It is not VideoEditTool, not Web Speech, and not #257's `ttsUtils`. `create()` runs `if (!(await logUsageNow())) return;` before `synth.mutateAsync`. Item (c) is a **PASS** on this page: a playable preview or a server synthesize call at 0 would have been a P1 / cost leak. Cross-tool item (c) is cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

C18 sibling: #257 text-read-aloud. The tool chunks are different (see `analysis/js-hashes.md`). Shared chrome only: `UsageAndUpgradeStrip-B8cemqQF.js`, `ToolPage-CA7fde-K.js`, and `slider-CxXLf5bh.js` (identical to #255–#257).

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (a) | Ctrl+P / print media at remain 0 injects the guard notice (“Today's trial uses are used up. Get a $1 day pass…”) but still visually leaks shell controls: Create audio, both Quick Buy buttons, and Share this tool. Cross-tool item (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. | `evidence/print-at-0.jpg`, `analysis/print-PrintGuard.tsx`, `now/px258-slim.json` → `print.leaked` | Hide action buttons and portals in print media too. |

## Not a defect here (cross-tool citations)

| Item | Result | Notes |
|---|---|---|
| (b) print guard price | PASS | `PrintGuard.tsx` hard-codes “Get a $1 day pass”. That is correct on this Professional page. It must stay tier-aware: $3 on Premium Applications (same hard-code was P1 on #245 and #256). |
| (c) playable preview / server call at 0 | PASS | Create audio at remain 0 opens the Professional cap dialog ($4.99 / $1). No `<audio>`, no result card, no toast, no `speech.synthesize`, no `usage.log`. Same in Firefox. The POSTs after the click were only `funnel.hit` / `insight.hit`. |

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 “Runs on your device” chip is misleading | The landing chips say “Files never stored” and “Runs on your device.” This tool sends the pasted text to FreeDailyPro’s voice server. The FAQ, tip, and Details are honest (“It is sent to our own voice server, turned into audio in memory and returned to you”). The chip contradicts that disclosure. | `evidence/desktop-loaded.jpg`, `cites/faq.txt`, `cites/sections.txt` | Change the chip on this page (for example “Spoken on our server, not stored”) so the first screen matches the FAQ. |
| P2-2 Voice-count copy is stale | The live voice menu has 13 English voices (Amy, Lessac, Ryan, Alba, Sarah, Bella, Sky, Nicole, Adam, Michael, Emma, George, Lewis). How to use it and Details still say “Choose a Voice (Amy, Lessac, Ryan or Alba)” and “Four English voices (three American, one British).” The 10 November 2026 API blog also lists only those four names. The page correctly says “English voices only for now” (no Devanagari, Arabic, or CJK voices are offered, and none are claimed). | `evidence/voices-open.jpg`, `cites/sections.txt`, `cites/blog-text-to-speech-api-weighted-calls-and-trial-limits-explained.txt` | Update How-to, Details, and the API blog to the live 13-voice list. Keep the “English only for now” line until other languages ship. |
| P2-3 No YouTube walkthrough | No VideoObject, no embed. Hydrated page links only the channel. `tools.csv` already listed the video as missing; that is still true. Check 10 FAIL; check 12 N/A. | `youtube/README.txt`, `now/px258-slim.json` → `seo.youtube` | Shoot a walkthrough that matches Professional, 10 trial uses/day, $1 / $4.99, server voices, MP3/WAV, the 3,000-character cap, and the current 13 voices. Disclose the server step. Use Professional Tools / trial-uses wording. |
| P2-4 locales | H1 stays “Text to Speech” in es/fr/de/pt/hi/ja. The blurb, Create audio, Voice, File type and Speed stay in English. Breadcrumb and the trial strip are translated. `/ar` is 404. Raw HTML hreflang is only en, es, x-default. A raw curl of `/ja` canonicals to the English URL; after hydration the canonical is `/ja/tool/text-to-speech`. | `evidence/locale-es.jpg` and siblings, `evidence/locale-ar.jpg` | Translate H1, blurb and controls; fix ja canonical in the document source; add `/ar` or drop it; put the full hreflang set in the document source. |
| P2-5 mobile overflow | Horizontal overflow at 320 (scrollWidth 329, +9 px) and 360 (377, +17 px). 390 is flush. Create audio is 36 px tall. | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg` | Tighten the strip / controls so 320 does not scroll sideways. |
| P2-6 Blog omits guest-tool prices | `/blog/text-to-speech-api-weighted-calls-and-trial-limits-explained` (200) correctly splits the browser tool from the API, but it does not state Professional, 10 trial uses/day, $1, or $4.99 for the page, and it still lists only four voices. | `cites/blog-text-to-speech-api-weighted-calls-and-trial-limits-explained.txt`, `evidence/blog-text-to-speech-api-weighted-calls-and-trial-limits-explained.jpg` | Keep the API tour; add the live Professional / trial-uses / $1 / $4.99 line for the browser twin, and refresh the voice list. |
| P2-7 Related tools omit Text Read Aloud | “More from Audio Tools” lists Transcribe Audio to Text, Extract Audio, and Audio Trimmer. Text Read Aloud is only reached from the tip, FAQ, and Guides (an empty-text link was also found). | `evidence/sections-open.jpg`, `now/px258-slim.json` → `sectionLinks` | Add Text Read Aloud to “More from Audio Tools.” |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Cap-dialog copy about removing a “Created with FreeDailyPro.com” mark “from your PDFs and images” is generic on an audio tool. | `evidence/create-at-0.jpg` | Mention audio output, or drop the mark sentence when it does not apply. |
| P3-2 | JSON-LD SoftwareApplication offer lists $4.99/month only, not the $1 day pass. | `cites/jsonld-SoftwareApplication.json` | Optional: include the day pass offer. |
| P3-3 | Banned-word flags on the usage strip (cited, not quoted): free-token, ad-free, unlimited. | `now/px258-slim.json` → `bodyFlags` | Use Professional Tools / trial-uses wording on the strip. |

## Not defects

- Item (c): Create audio at 0 is blocked in Chromium and Firefox. No playable preview. No `speech.synthesize` cost leak.
- Item (b): $1 is correct on Professional.
- Typo set (4.200, 1e9, 10-20, 49,99, -1, 7.5): N/A. Speed is a labelled Radix slider (0.5–2 step 0.1). There is no pitch control and no typable number box. Keyboard Home/End clamp to 0.5 and 2.
- Character cap: 3,001 characters shows “too long, please shorten it or make the audio in parts” and disables Create audio. Empty Create is disabled. PASS.
- Privacy (copy, not the chip): FAQ, tip, and Details disclose the server step and say the text is not stored, logged, or shared. PASS for that copy. The misleading chip is P2-1.
- Voices: 13 English (US/UK) voices, all enabled. The page claims “English voices only for now,” which matches the list. It does not claim Devanagari, Arabic, or CJK coverage. There is no neural-vs-standard label in the UI.
- MP3 vs WAV / ffprobe / SSML / server-error path: not exercised. Remain was 0 and uses were not spent; `speech.synthesize` was not called. Source shows MP3/WAV toggle, a generic “Couldn't create the audio. Please try again.” catch, and no SSML controls. FAQ tells people to spell out abbreviations. N/A until a use is available.
- No Reset button. Source clears the result when the text changes or a new create starts. N/A as a labelled control.
- Quick Buy: Day pass $1, email only, no card field.
- axe: 0 violations on the loaded page (Voice, File type, Speed, and the textarea are named). PASS.
