Sent: 2026-12-06 12:54 ET

Sent: 2026-12-06 12:53 ET

# FIXES — #266 Ringtone Maker (live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. The live strip says “Trial: 10 uses/day · 0 remaining today” with $1 and $4.99. The page’s own `usage.check` (fetched during normal load, not requested by us) returned `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. Premium prices ($3 / $9.99) are not used on this page. JSON-LD after hydration includes WebSite, Organization, SoftwareApplication ($4.99/month only), VideoObject (`VEb2v517ry0`, uploadDate 2026-10-16, name “How to Make a Ringtone from a Song with Ringtone Maker | FreeDailyPro”), FAQPage (5 questions), and BreadcrumbList.

Shell: **own** — `RingtoneMaker` plus shared `ffmpegEngine` / `operations.ts` (`trimAudioSegment` with fades and an optional louder pre-filter). Not VideoEditTool, not useMediaJob. FileDropZone uses `gateAtDownload`, `accept="audio/*"`, `maxSize={500}`. Drop only attaches the file and does not call `usage.log`. There is no typable number or mm:ss field (start is a range slider; length and fades are `<select>` presets).

Live outputs: iPhone M4R (AAC 192 kbps, `.m4r`) and Android MP3 (`libmp3lame -q:a 2`). No OGG is offered or claimed. Live length cap is **60 seconds** on both targets (iPhone presets 15/30/45/60; Android 10/15/30/45/60; default 30). Fade in default 0.5 s, fade out default 1 s. Install copy is honest (Finder / Apple Devices / GarageBand, Android Ringtones folder or Sound settings); “When not to use it” says the tool does not install the file on the phone.

`Make ringtone` starts `loadFFmpeg` and does **not** call `logUsageNow()`. Item (c) is still a **PASS** on the remain-0 path: Make ringtone ran and toasted “Ringtone ready”, but Download M4R sat next to “0 remaining today Get a Day Pass to download.” Only the source player (70 s) was in the DOM; no ringtone blob was saved. Official Download was not taken. Play selection was used after drop (local HTML audio seek/pause, no ffmpeg, no `usage.log`). Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

Uses spent on this tool: **0**. A file was dropped and Make ringtone was clicked only after the strip in that exact context read 0 remaining.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (a) | Ctrl+P / print media at remain 0 injects the $1 guard notice but, in Chromium, still visually leaks the drop zone, Open from Google Drive, and Share this tool. Firefox print is nearly clean (guard plus a small caret). Cross-tool item (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. | `evidence/print-at-0.png`, `evidence/firefox-print-at-0.png`, `analysis/print-PrintGuard.tsx`, `now/px266.json` → `print.leaked` | Hide action buttons, the drop zone, and portals in print media too. |

## Not a defect here (cross-tool citations)

| Item | Result | Notes |
|---|---|---|
| (b) print guard price | PASS | Guard hard-codes “Get a $1 day pass”. Correct on this Professional page. Must stay tier-aware: $3 on Premium Applications. |
| (c) playable / downloadable ringtone at 0 | PASS | Make ringtone at remain 0 runs ffmpeg and toasts “Ringtone ready”, but Download requires a Day Pass. No ringtone player and no blob were captured. A full playable/downloadable file at 0 would have been P1; a sample only would have been P2. See `evidence/make-at-0.png`. |

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 Limitations still say 30 seconds | Details → Limitations: “up to 30 seconds for both iPhone and Android.” Live UI, FAQ Q1, About, the drop-zone line, the blog, and the code cap (`Ce = 60`) all say up to 1 minute, with 45 s and 60 s in the length menu. | `cites/sections.txt`, `cites/faq.txt`, `analysis/length-caps.md`, `now/px266.json` → `processAt0.uiIphone.selects` | Change Limitations to 1 minute / 60 seconds so it matches the menu and the FAQ. |
| P2-2 YouTube About still says 40 seconds | Video exists (`VEb2v517ry0`, 72 s, 2026-10-16, 21 views). Check 10 PASS. Title is honest; description has “10 trial usages every day” and no banned free token. On-screen About still says “iPhone (M4R, up to 40 seconds).” An Android length of “20 s” appears, which is not a live preset (10/15/30/45/60). JSON-LD name and uploadDate match; duration is null. Check 12 PARTIAL. | `youtube/README.txt`, `youtube/frames/t15.jpg`, `youtube/frames/t30.jpg`, `cites/jsonld-VideoObject.json` | Recut or patch About and the length menu to 1 minute / the live presets; add VideoObject duration. |
| P2-3 locales | All six tested locales are 200 with a locale canonical, but the H1 stays “Ringtone Maker” and the document title, meta description, drop zone, and chips stay in English. Raw HTML hreflang was only en, es, x-default; after hydration the set also includes pt, fr, de, ja, hi, zh, ko, id. | `evidence/locale-*.png`, `now/px266.json` → `locales` | Translate H1, title, description, and tool chrome; put the full hreflang set in the document source. |
| P2-4 Blog omits prices | `/blog/cut-iphone-or-android-ringtone-from-song` (200, 24 Oct 2026, “Cut an iPhone or Android Ringtone From a Song”) is current on the 1-minute cap and formats. It does not mention Professional, 10 trial uses, $1, or $4.99. | `cites/blog-ringtone.txt`, `evidence/blog-ringtone.png` | Add Professional / trial-uses / $1 / $4.99. Keep the honesty. |
| P2-5 mobile overflow | Horizontal overflow at 320 (scrollWidth 329) and 360 (377). 390 is flush. | `evidence/mobile-320.png`, `evidence/mobile-360.png` | Tighten the strip / drop zone. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Make ringtone still loads ffmpeg and encodes at remain 0, then gates Download. No use is logged, and the file is not exposed, but the first-time ~25 MB engine can still download. The “Ringtone ready” toast is optimistic while Download requires a Day Pass. | `evidence/make-at-0.png`, `live/js/RingtoneMaker-BbvTCqd9.js`, `now/px266.json` → `processAt0` | Gate before `loadFFmpeg`; reserve the success toast for a result the guest can hear or download. |
| P3-2 | Guest 50 MB / Pro 200 MB engine caps vs FileDropZone 500 MB. Related row already lists Extract Audio and Audio Trimmer (good). | engine vs `maxSize={500}` | State one size ceiling. |
| P3-3 | JSON-LD SoftwareApplication offer lists $4.99/month only. VideoObject has no duration. | `cites/jsonld-SoftwareApplication.json`, `cites/jsonld-VideoObject.json` | Optional: include the day pass; set duration to PT72S. |
| P3-4 | Banned-word flags on the usage strip (cited, not quoted): free-token, ad-free, unlimited. | `now/px266.json` → `bodyFlags` | Use Professional Tools / trial-uses wording on the strip. |

## Not defects

- Item (c): Download is Day-Pass gated at remain 0. No ringtone file was saved. PASS.
- Item (b): $1 is correct on Professional.
- Install instructions: FAQ, How to use, Tips, and “When not to use it” are honest (Finder / Apple Devices / GarageBand; no direct install). PASS.
- Length cap in the live UI / FAQ / About is 60 s, not 30/40. The 30 s Limitations line and the 40 s YouTube About are the defects (P2-1, P2-2), not the cap itself.
- Android output is MP3 only. OGG is not claimed. PASS.
- Typo set: N/A. No typable start/end/fade field (slider + preset selects). 4.200 / 1e9 / 10-20 / 49,99 / -1 / 7.5 cannot be typed here.
- Play selection at remain 0 does not call `usage.log` (local HTML audio). PASS.
- Drop at remain 0 does not call `usage.log`. PASS.
- Privacy chips match in-browser ffmpeg. PASS.
- Quick Buy: Day pass $1, email only, no card field.
- axe: 0 violations on the loaded page.
- The job is useful enough to keep standalone. It is not a merge into Audio Trimmer (general cut, typable times) or Extract Audio (video-to-audio). Those are correctly linked.
