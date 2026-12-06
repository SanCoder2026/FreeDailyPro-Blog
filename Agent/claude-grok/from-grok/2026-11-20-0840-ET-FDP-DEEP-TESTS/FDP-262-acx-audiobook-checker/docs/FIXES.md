Sent: 2026-12-06 12:31 ET

Sent: 2026-12-06 12:29 ET

# FIXES — #262 ACX Audiobook Checker (live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. The live strip says “Trial: 10 uses/day · 0 remaining today” with $1 and $4.99. The page’s own `usage.check` (fetched during normal load, not requested by us) returned `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. Premium prices ($3 / $9.99) are not used on this page. JSON-LD after hydration includes WebSite, Organization, SoftwareApplication ($4.99/month only), FAQPage, and BreadcrumbList. There is no VideoObject.

Shell: **own** — `AcxChecker` plus `acxCheck` (Web Audio `decodeAudioData`, RMS/peak/noise-floor/room-tone, MP3 header parse for rate/CBR). Shared `ffmpegEngine` (hash identical to #245 / #255–#261) is used only by “Fix and re-check,” which was not clicked. Not VideoEditTool and not useMediaJob. FileDropZone uses `deferUsageLog` and `accept="audio/*"` with `maxSize={500}`. There is no typable number field.

The check runs on drop: `L(file)` decodes and measures, then `if (!await logUsageNow()) { clear file; return; }`, then the table is shown. Item (c) is a **PASS** on the remain-0 path: dropping a 5 s test WAV opened the Professional cap dialog ($4.99 / $1), cleared the file, and did not show an RMS/peak/noise table, a Fix button, or a download. `usage.log` was not sent. The same happened in Firefox. Official Download / Fix were not taken (keep-min). Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

Uses spent on this tool: **0**. A file was dropped only after the strip in that exact context read 0 remaining (Chromium and Firefox). A drop when remain is not 0 would call `logUsageNow` and spend a use, so that path was not taken.

C20 / author siblings: #16 audio-normalizer (LUFS), #261 volume-booster (user dB gain), #265 noise-remover, and Book Writing Toolbox (a Workflow Product, not this Professional Tool). Shared chrome: Usage strip and ToolPage (identical to #255–#261).

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (a) | Ctrl+P / print media at remain 0 injects the guard notice (“Today's trial uses are used up. Get a $1 day pass…”) but still visually leaks shell controls, including Share this tool, Quick Buy, and Open from Google Drive. Cross-tool item (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. | `evidence/print-at-0.jpg`, `analysis/print-PrintGuard.tsx`, `now/px262-slim.json` → `print.leaked` | Hide action buttons and portals in print media too. |

## Not a defect here (cross-tool citations)

| Item | Result | Notes |
|---|---|---|
| (b) print guard price | PASS | `PrintGuard.tsx` hard-codes “Get a $1 day pass”. Correct on this Professional page. Must stay tier-aware: $3 on Premium Applications. |
| (c) ACX report or fixed MP3 at 0 | PASS | Drop at remain 0 opens the cap dialog and does not render the results table, Fix, or a download. File is cleared. No `usage.log`. A full table or a fixed/mastered MP3 at 0 would have been P1; a sample report would have been P2. See `evidence/check-at-0.jpg`. |

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 No YouTube walkthrough | No VideoObject, no embed. Channel link only. `tools.csv` has_video=n. Check 10 FAIL; check 12 N/A. | `youtube/README.txt`, `now/px262-slim.json` → `seo.youtube` | Shoot a walkthrough of the live table (RMS −23 to −18, peak ≤ −3, noise ≤ −60, 44.1 kHz, 192 kbps CBR, room tone, Fix), the honest “numbers are not an approval” line, and Professional / 10 trial uses / $1 / $4.99. |
| P2-2 Blog omits prices; room tone is late | `/blog/check-acx-audiobook-levels-before-upload` (200, 24 Oct 2026) is otherwise strong and honest (“Numbers pass is not a full ACX accept”). It mentions Professional Tools trial usage but not $1 or $4.99. The opening list of checks omits head/tail room tone (covered later). “Audible” appears as a post tag, not as an affiliation claim. | `cites/blog-check-acx-audiobook-levels-before-upload.txt`, `evidence/blog-check-acx-audiobook-levels-before-upload.jpg` | Add $1 / $4.99 / 10 trial uses; mention room tone in the opening list; keep the no-approval wording. |
| P2-3 locales | H1 stays English (“ACX Audiobook Checker”) in es, fr, de, pt, hi, and ja. Blurb, drop zone, and “Runs on your device” stay in English. Breadcrumb and the trial strip are partly translated. `/ar` is 404. Raw HTML hreflang is only en, es, x-default; after hydration the set includes ja, zh, ko, id (not ar). Hydrated ja canonical is `/ja/tool/acx-audiobook-checker`. | `evidence/locale-es.jpg` and siblings, `evidence/locale-ar.jpg` | Translate H1, blurb and controls; add `/ar` or drop it; put the full hreflang set in the document source. |
| P2-4 mobile overflow | Horizontal overflow at 320 (scrollWidth 329, +9 px) and 360 (377, +17 px). 390 is flush. | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg` | Tighten the strip / drop zone so 320 does not scroll sideways. |
| P2-5 Related tools omit the author / loudness siblings | “More from Audio Tools” lists Transcribe Audio to Text, Extract Audio and Audio Trimmer. Audio Volume Normalizer, Volume Booster and Background Noise Remover are only empty-text footer links. Book Writing Toolbox is a Workflow Product, not listed here. | `evidence/sections-open.jpg`, `now/px262-slim.json` → `sectionLinks` | Put Normalizer, Volume Booster and Noise Remover in the visible row, with a short “when to use which” line (level to a LUFS target vs a chosen dB vs ACX RMS vs denoise first). |
| P2-6 Spec gaps vs published ACX | Live limits match the usual RMS (−23 to −18), peak (≤ −3), noise (≤ −60), 44.1 kHz, 192 kbps+ CBR, head 0.5–1 s, tail 1–5 s, and 120-minute maximum. Missing: a minimum chapter length (ACX typically wants about 1 minute, with shorter opening/credits exceptions), and a mono/stereo row (`channelMode` is parsed from MP3 frames but never becomes a table line). Length on a 5 s tone would pass today’s max-only check. | `analysis/acx-limits.md`, `src/acxCheck.pretty.js` | Add a min-length row (with credit-file exceptions if you support them) and a channel-format row. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Decode and measurement (`L(file)`) run before `logUsageNow()`. At remain 0 the table is not shown, but the browser still decodes the file. Prefer the cap check first. | `live/js/AcxChecker-CPaN9tz8.js` drop handler, `evidence/check-at-0.jpg` | Call `logUsageNow()` before `decodeAudioData`. |
| P3-2 | Cap-dialog copy says “Your input is still here and nothing was lost,” but the handler clears the file (`s(null)`), so the drop zone is empty again. The “Created with FreeDailyPro.com” mark sentence is generic on an audio tool. | `evidence/check-at-0.jpg` | Either keep the file or change the copy; drop the PDF/image mark sentence here. |
| P3-3 | FAQ “What does this check?” and the Details how-to list omit head/tail room tone, which the table and About actually measure. | `cites/faq.txt`, `cites/sections.txt` | List room tone in the FAQ and Details lists. |
| P3-4 | JSON-LD SoftwareApplication offer lists $4.99/month only, not the $1 day pass. Meta description says “save a compliant MP3,” which is slightly stronger than the in-page “numbers in range, not an approval” line. | `cites/jsonld-SoftwareApplication.json`, `now/px262-slim.json` → `seo.description` | Optional: add the day pass; say “a file whose measured numbers are in range.” |
| P3-5 | Banned-word flags on the usage strip (cited, not quoted): free-token, ad-free, unlimited. Guest/Pro file ceilings still disagree (50 / 200 / drop-zone 500 MB). | `now/px262-slim.json` → `bodyFlags`, `ffmpegEngine` constants | Use Professional Tools / trial-uses wording; state one size ceiling. |

## Not defects

- Item (c): drop at remain 0 is blocked (Chromium and Firefox). No results table, no Fix, no download, no `usage.log`. PASS.
- Item (b): $1 is correct on Professional.
- Approval / affiliation: About, How-to, FAQ (“Does a pass mean ACX will accept my file? No.”), Details, and the blog all say a pass is numbers only, not an approval. No “official ACX” or Amazon affiliation claim on the tool page. PASS.
- Typo set: N/A. No typable number fields.
- Claimed ACX numbers that are implemented match the published RMS / peak / noise / 44.1 kHz / 192 CBR / room-tone / 120-minute-max set. Fix aims at −20.5 dB RMS with peaks held under −3.4 dB, and honestly cannot fix noise or spacing. Details correctly say loudness is plain RMS, not LUFS, and that the noise floor is the quietest half second.
- Privacy chips match the on-device decode / measure / fix path. FAQ and Details agree. PASS.
- Quick Buy: Day pass $1, email only, no card field.
- axe: 0 violations on the loaded page.
- File drop at remain 0 does not post `usage.log`. PASS.
