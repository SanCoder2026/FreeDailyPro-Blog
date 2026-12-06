Sent: 2026-12-06 11:18 ET

Sent: 2026-12-06 11:16 ET

# FIXES — #252 Reverse Video (live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. Live `usage.check` returns `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. The trial strip and cap dialog show `$1` / `$4.99`. The page is not a Workflow plan and is not GATED. JSON-LD SoftwareApplication (captured in `cites/`) lists $4.99/month only (no $1 day pass); a later curl of the raw HTML contained only WebSite and Organization nodes (the tool/video schema may be client-injected). Every fresh context, including Firefox, opened at remain 0 (IP-keyed pool). Official Download was not taken (0 uses spent; `usage.log` count 0; keep-min held).

This page uses the `VideoEditTool` shell (`VideoEditTool-NuQ8IGvr.js`), IDENTICAL to #248 Change Video FPS and #250 Mute Video, plus `planReverse` in `videoEdits-CWDYt8il.js` (also IDENTICAL). Unique wrapper: `ReverseVideo-TzjI29XN.js`. `VideoEditTool.run()` does not call `logUsageNow()`. `FileDropZone` is `gateAtDownload`. At remain 0, Reverse produced a full playable result. Item (c) is a P1 here, as on #247/#248/#250/#251, not a pass as on #249.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (c) | At remain 0, Reverse still runs, toasts “Video reversed”, and shows a playable result `<video>` (red-then-blue clip: 320×240, 2.02 s, controls, not locked, audio present). Remain stays 0; no `usage.log`. Official Download then opens the Professional cap dialog ($4.99 monthly, $1 day pass) and does not save a file (`logDelta` 0). Cross-tool item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. `ResultPreview` defaults `holdWhenTrialUsed` to true, but the video branch never honours it. Same in Firefox (byte-identical 36,023-byte MP4, sha256 `fae208df20fa0196518f3699f255078f93b59b6862a3e39c5ba2aa2e8b904262`). | `evidence/after-reverse-0.jpg`, `evidence/download-at-0.jpg`, `evidence/videos/chromium-red-blue-reversed.mp4`, `now/px252.json` → `reverse0`, `src/VideoEditTool.tsx`, `src/ReverseVideo.tsx` | Gate the encode: call `logUsageNow()` at the start of `VideoEditTool.run()` (this also covers #248 / #250 and later rotate / speed / trim tools that share the shell) and return if it is not allowed. Honour `holdWhenTrialUsed` for video previews. Do not regress the Download gate, which already works. |
| P1-2 item (a) | Ctrl+P / print media at remain 0 injects the guard message but still leaks shell controls: Download video, Save to Google Drive, Save to my cloud storage, New, Share this tool. Cross-tool (a) from the same consolidated fixes and addendum. The result `<video>` itself was hidden. | `evidence/print-after-reverse-0.jpg`, `analysis/print-guard-snippet.txt` | Hide action buttons and portals in print media too. |

Item (b) is already correct here: the guard says “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.” Keep it tier-aware.

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 locales | `/es` `/fr` `/de` `/pt` `/hi` are 200 with self-canonicals. The H1 stays “Reverse Video” in every locale; the blurb and drop copy stay in English (“Play a short video backwards, picture and sound, in your browser”). `/ar` is 404. `/ja` is 200 but its canonical points at the English URL (zh/ko/id also 200; same pattern as siblings). The English page’s hreflang set is only en, es, and x-default, even though locale pages advertise a broader set (en, es, pt, fr, de, ja, hi, zh, ko, id, x-default). Trial-strip prices are present (fr/de use `1 $` / `4,99 $`). | `evidence/locale-es.jpg` and siblings | Translate the H1, blurb, and drop copy; give ja/zh/ko/id a self-canonical; add `/ar` or drop it from any future hreflang; put the full hreflang set on the English page too. |
| P2-2 YouTube wording | Walkthrough `1hAwFEuYcB8` exists (upload 2026-10-16, 61 s). The description correctly says “10 trial usages every day” and does not mention $1 / $4.99. On-screen strip shows Trial 10 uses/day with $1 and $4.99, but uses the banned ad-free / unlimited phrasing. f-02 still shows “9 remaining today” after a file is selected, which is stale versus the current `gateAtDownload` behaviour. End card is Subscribe / Like / Share only. | `youtube/README.txt`, `youtube/frames/f-01.jpg`–`f-07.jpg`, `youtube/meta-slim.json` | Refresh the description and strip wording (keep $1 / $4.99 and 10 trial uses/day; drop the banned phrasing). Reshoot the remaining-count moment so it matches gate-at-download. |
| P2-3 VFR input | A variable-frame-rate source (2.866666 s, 45 frames, `avg_frame_rate` 22500000/1433333 ≈ 15.7 fps, audio 2.000 s) became CFR 30 fps at 2.966667 s with 89 frames; audio stayed ~2.02 s. Duration and frame count are not preserved, so picture and sound can drift on VFR clips. CFR sources keep frame count and video duration (container may be +20 ms from AAC priming). | `analysis/ffprobe-results.json`, `evidence/videos/chromium-vfr-reversed.mp4`, `evidence/after-vfr.jpg` | Preserve source timestamps / duration when reversing VFR, or document that VFR is converted to 30 fps CFR and may change length. |
| P2-4 mobile overflow | Horizontal overflow at 320 (scrollWidth 329, +9 px) and 360 (377, +17 px). 390 is flush. Reverse / Reset are 36 px tall. | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg` | Tighten the uploaded-file / preview row so 320 does not scroll sideways; enlarge the primary actions a little on narrow viewports. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | 480p downscale of 1280×720 becomes 854×480 (correct even width) but SAR is 1280:1281, not 1:1, to hold DAR 16:9. `planReverse` does not `setsar=1` (unlike #251 `planReframe`). | `analysis/ffprobe-results.json` → `chromium-720p-to-480p.mp4` | Add `setsar=1` (and even-width scale) so square pixels are explicit. |
| P3-2 | The “too long for memory” message is only shown when Reverse runs, not as a pre-run estimate, even though the how-to note says the page will tell you the longest length it can handle. The cap itself (`REVERSE_BUDGET_BYTES` 700e6, `MAX_REVERSE_CHUNKS` 150, ~16 s/piece at 720p30, ~7 s at 1080p30, 480p option) is documented in FAQ and blog and was source-reviewed, not live-hit (a long 1080p clip was not built; do not spend a use on that after the gate is added). | `src/videoEdits.ts` `planReverse`, `cites/faq.txt`, page note in `now/px252.json` | Optional: show the computed max seconds before Reverse is clicked. |
| P3-3 | Cap-dialog copy about removing a “Created with FreeDailyPro.com” mark “from your PDFs and images” is generic on a video tool. The same dialog says a plan “gives unlimited use.” | `evidence/download-at-0.jpg` | Mention video output, or drop the mark sentence when it does not apply; avoid “unlimited” in the cap copy. |
| P3-4 | Banned-word scan flags on the visible page (cite only): `free-token`, `ad-free`, `unlimited` (usage strip and footer). | probe `bannedFlags` | Use approved Professional Tools / trial-uses phrasing in the strip. |
| P3-5 | A leftover “Video reversed” toast was still visible after a later not-a-video rejection. | `now/px252.json` → `notAVideo` | Clear stale toasts when a new file is chosen or rejected. |
| P3-6 | JSON-LD SoftwareApplication offer (when present) lists $4.99/month only, not the $1 day pass. A raw curl of the document source in this run contained only WebSite and Organization (VideoObject / SoftwareApplication were saved earlier in `cites/`). English hreflang is incomplete (see P2-1). | `cites/jsonld-SoftwareApplication.json`, `cites/videoobject.json`, `live/page.html` | Optional: include the day pass offer; ensure the tool and video nodes are in the document source; expand English hreflang. |

## Not defects

- Reverse quality matches the FAQ, blog, and `planReverse`: picture and sound are reversed together (`reverse` + `areverse`). On `corpus/red-then-blue-2s.mp4` (1 s red + 440 Hz, then 1 s blue + 880 Hz):
  - Source first-frame PNG md5 `b01b30dbb05f9fede524af83b922e504` (RGB 253,0,0); last-frame md5 `b9523dc252abbb3d22056c09a7a78779` (RGB 0,0,254).
  - Output first frame is pixel-identical to the source last frame (same md5); output last frame is pixel-identical to the source first frame.
  - Audio: source first 0.4 s is 440 Hz, last 0.4 s is 880 Hz; output first 0.4 s is 880 Hz, last 0.4 s is 440 Hz. Correlation of output PCM against time-reversed source PCM is 1.0.
  - 60 frames, 30 fps, 320×240, video duration 2.000 s preserved (container 2.020 s). Output is always MP4, libx264, AAC when audio is present.
- 480p checkbox on a 1280×720 clip yields 854×480, 30 fps, 30 frames, video duration 1.000 s, audio kept.
- Silent source stays silent (no audio stream added); 10 fps and 20 frames preserved; duration 2.000 s.
- WebM (vp9 + opus) and MOV become MP4 (h264 + aac); short 3-frame clip stays 3 frames (video 0.100 s).
- Firefox red-then-blue output is byte-identical to Chromium (36,023 bytes, same sha256).
- Boomerang / loop is not offered on this page. FAQ and blog correctly say: Reverse the clip, then use Merge Videos to join the original and the reversed copy. N/A, not a silent missing control.
- Typo set is N/A (the only option is the 480p checkbox; no numeric field).
- Reset clears the file, the 480p checkbox, and the action row.
- A text file is rejected (“isn't a video file”). A fake MP4 is refused (“No picture was found in this file. Is it really a video?”). No result, no Download.
- Official Download at 0 is correctly blocked (no file, no `usage.log`).
- Quick Buy Day Pass shows `$1` and an email field only; no card was opened or submitted.
- Print guard price is already $1 (b OK).
- FAQ and `/blog/play-video-clip-backwards-for-effects` (200; `/blog/reverse-video` is 404) match the shipped behaviour: Professional, 10 trial uses, $1, $4.99, 50/200 MB, 480p checkbox, 700 MB budget, piece lengths, clicks at joins, Merge for a forward-and-back loop, not uploaded.
- axe: 0 violations on the initial desktop load (wcag2a/aa).

The encode path was live-verified at remain 0 only because the item (c) gate is missing. After the gate is added, re-run stream checks with a remaining trial use. Do not spend uses on a retry while the counter-keying check is running in parallel.
