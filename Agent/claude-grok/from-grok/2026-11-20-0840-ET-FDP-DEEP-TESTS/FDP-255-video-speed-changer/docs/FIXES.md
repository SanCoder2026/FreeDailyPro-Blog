Sent: 2026-12-06 11:45 ET

Sent: 2026-12-06 11:43 ET

# FIXES — #255 Video Speed Changer (live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. Live `usage.check` returns `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. The trial strip shows `$1` / `$4.99`. The page is not a Workflow plan and is not GATED. JSON-LD in the document source includes SoftwareApplication ($4.99/month only), VideoObject, FAQPage, BreadcrumbList, WebSite and Organization. Every fresh context, including Firefox, opened at remain 0 (IP-keyed pool). Official Download was not taken (0 uses spent; `usage.log` count 0; keep-min held).

This page uses **VideoEditTool** (`VideoEditTool.tsx` + `planSpeed` / `atempoChain` in `videoEdits.ts`, wrapped by `VideoSpeed.tsx`). It is not `useMediaJob` and not a one-off shell. `FileDropZone` is `gateAtDownload`. `VideoEditTool.run()` does not call `logUsageNow()`. At remain 0, Change speed produced a full result and a “Speed changed” toast. Item (c) is a P1 here, as on #247/#248/#250–#254, not a pass as on #249.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (c) | At remain 0, Change speed still runs, toasts “Speed changed”, and attaches a playable result (2× of a 2.000 s 440 Hz clip: 1.020 s container, 30 frames at 30 fps, pitch still 440 Hz). Remain stays 0; no `usage.log`. Official Download then opens the Professional cap dialog ($4.99 monthly, $1 day pass) and does not save a file (`logDelta` 0). The same 2× output in Firefox is byte-identical (20,605 bytes, sha256 `fbc0bcfe649b1714bf2045fe96ae04072f08edb8b889a86ad597fe52a1650c7a`). Cross-tool item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. | `evidence/after-2x-0.jpg`, `evidence/download-at-0.jpg`, `evidence/videos/chromium-2x-tone.mp4`, `now/px255-slim.json` → `speed0` / `download0`, `src/VideoEditTool.tsx` | Call `logUsageNow()` at the start of `VideoEditTool.run()` and return if the use is not allowed. Do not regress the DownloadButton cap, which already works. Honour `holdWhenTrialUsed` if a preview should stay visible. |
| P1-2 item (a) | Ctrl+P / print media at remain 0 injects the guard message but still leaks shell controls: Download video, Save to Google Drive, Save to my cloud storage, New, and Share this tool. Cross-tool (a) from the same consolidated fixes and addendum. | `evidence/print-after-speed-0.jpg`, `analysis/print-guard-snippet.txt` | Hide action buttons and portals in print media too. |

Item (b) is already correct here: the guard says “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.” Keep it tier-aware.

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 No blog post | There is no `/blog/video-speed-changer` (404). The sitemap lists only `/blog/audio-speed-changer` as a speed-related post. tools.csv already flags 0 blog links. Check 9 is FAIL. | curl 404, sitemap, `cites/` (none) | Publish a short post that matches the live tool: 0.25×–4×, pitch kept (`atempo` chain), frame-hold slow motion (not interpolation), output fps capped at 60, 10 trial uses/day, Professional, $1, $4.99, in-browser. |
| P2-2 locales | `/es` `/fr` `/de` `/pt` `/hi` `/ja` are 200 but the H1 stays “Video Speed Changer” and the blurb / drop copy stay in English. `/ar` is 404. Raw HTML hreflang is only en/es/x-default; the hydrated page has the full set. A raw curl of `/ja` canonicals to the English URL; after hydration the canonical is `/ja/tool/video-speed-changer`. fr/de `$1` / `$4.99` scans miss because of `1 $` / `4,99 $`. | `evidence/locale-es.jpg` and siblings | Translate H1, blurb and drop copy; fix ja canonical in the document source; add `/ar` or drop it; put the full hreflang set in the document source. |
| P2-3 mobile overflow | Horizontal overflow at 320 (scrollWidth 329, +9 px) and 360 (377, +17 px). 390 is flush. Change speed is 36 px tall. | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg` | Tighten the uploaded speed-row / preview so 320 does not scroll sideways. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Cap-dialog copy about removing a “Created with FreeDailyPro.com” mark “from your PDFs and images” is generic on a video tool. The same dialog says a plan “gives unlimited use.” | `evidence/download-at-0.jpg` | Mention video output, or drop the mark sentence when it does not apply; avoid “unlimited” in the cap copy. |
| P3-2 | Banned-word scan flags on the visible page (cite only): `free-token`, `ad-free`, `unlimited` (usage strip and footer). | probe `bodyFlags` | Use approved Professional Tools / trial-uses phrasing in the strip. |
| P3-3 | JSON-LD SoftwareApplication offer lists $4.99/month only, not the $1 day pass. | `cites/jsonld-SoftwareApplication.json` | Optional: include the day pass offer. |
| P3-4 | Leftover “Speed changed” toast was still visible after a later “isn't a video file” rejection. Some container durations are a few tens of milliseconds over source/speed (2× is 1.020 s vs 1.000 s) from AAC padding; the video frame count is exact (30 frames at 30 fps). | `now/px255-slim.json` → `notAVideo`, `analysis/ffprobe-results.json` | Clear stale toasts; the AAC pad is expected, not a user-facing bug. |
| P3-5 | YouTube `kJRTfIjQrFA` (2026-10-16, 61 s) is titled and shot accurately (0.25×–4×, current presets/slider/Change speed, $1 and $4.99 visible in the trial strip). The description says “10 trial usages every day” and omits $1 / $4.99 (those prices appear only on screen). | `youtube/README.txt`, `youtube/frames/f-02.jpg` | Add $1 / $4.99 to the description; prefer “trial uses.” |

## Not defects

- Pitch is preserved, as claimed. A 2.000 s 440 Hz tone stays 440 Hz at 0.25×, 0.5×, 1.75×, 2×, 3× and 4× (`atempo` chains 4× as `2,2` and 3× as `2,1.5`).
- Output duration follows source/speed on the video clock: 0.25× → 8.000 s / 240 frames; 0.5× → 120 frames; 2× → 30 frames; 3× → 20 frames; 4× → 15 frames; all stay 30 fps (not 7.5 or 120). Silent 2× of a 10 fps clip is 1.000 s, 10 frames, no audio.
- Slow motion holds existing frames; it does not interpolate. A 2 s eight-colour clip (60 frames, 9 unique hashes) at 0.25× is 240 frames with the same 9 unique hashes, and each colour run is exactly 4× as long (8→32, 7→28, …). Matches the FAQ and the tip.
- Slider is a range input (min 0.25, max 4, step 0.05), not a typable field. Out-of-range values clamp: `4.200` / `1e9` / `7.5` / `16` → 4×; `0` / `0.1` / `-1` → 0.25×. `0.25` and `4` are accepted. There is no text box for the typo strings `10-20` / `49,99` (the range control does not take a typed time-like token). Presets 0.25 / 0.5 / 0.75 / 1.5 / 2 / 3 / 4 and a custom 1.75× slider value all work.
- WebM and MOV inputs become Exact-style MP4 at 2× (0.516 s / 0.515 s of a 1 s source, 15 frames, 30 fps). A fake `.mp4` is accepted on drop, then refused with “No picture was found in this file. Is it really a video?” — no success toast, no Download, remain 0. A `.txt` is rejected on drop. Reset clears the file.
- Official Download at 0 is correctly blocked (no file, no `usage.log`).
- Print guard price is already $1 (b OK).
- axe: 0 violations on the initial desktop load (wcag2a/aa).
- FAQ, About and the tip match the live engine (pitch, frame-hold slow-mo, 0.25×–4×, fps cap 60).
- Firefox 2× is byte-identical to Chromium (20,605 bytes, sha256 `fbc0bcfe649b1714bf2045fe96ae04072f08edb8b889a86ad597fe52a1650c7a`).

The encode path was live-verified at remain 0 only because the item (c) gate is missing. After the gate is added, re-run stream checks with a remaining trial use. Do not spend uses on a retry while the counter-keying check is running in parallel.
