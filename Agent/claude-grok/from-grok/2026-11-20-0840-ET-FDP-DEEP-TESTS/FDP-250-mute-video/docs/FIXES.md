Sent: 2026-12-06 11:00 ET

Sent: 2026-12-06 10:59 ET

# FIXES — #250 Mute Video (live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. Live `usage.check` returns `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. The trial strip and cap dialog show `$1` / `$4.99`. The page is not a Workflow plan and is not GATED. JSON-LD SoftwareApplication lists $4.99/month only (no $1 day pass). Every fresh context, including Firefox, opened at remain 0 (IP-keyed pool, same as #245–#249). Official Download was not taken (0 uses spent; `usage.log` count 0; keep-min held).

Unlike #249, this tool does **not** call `logUsageNow()` before ffmpeg. `FileDropZone` is set to `gateAtDownload`, and `VideoEditTool.run()` encodes immediately. That is the same shared shell as #248 (`VideoEditTool-NuQ8IGvr.js` is IDENTICAL). At remain 0, Remove sound produced a full playable muted file and a “Sound removed” toast. Download was then correctly blocked. Item (c) is a P1 here, as on #247/#248, not a pass as on #249.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (c) | At remain 0, Remove sound still runs, toasts “Sound removed”, and shows a playable muted `<video>` (2.000 s, 320×240, controls, not locked). Remain stays 0; no `usage.log`. Official Download then opens the Professional cap dialog ($4.99 monthly, $1 day pass) and does not save a file (`logDelta` 0). Cross-tool item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`: a full playable result at 0 is P1 (a sample would be P2). `ResultPreview` defaults `holdWhenTrialUsed` to true, but the **video** branch never honours it (the audio branch does). `VideoEditTool` never calls `logUsageNow`. Same in Firefox (byte-identical 13,065-byte MP4, sha256 `6e07bf25fa79efe491c3a32aeb7640a4279b6de694dfe5e74dfcff6519dd9524`). | `evidence/after-mute-0.jpg`, `evidence/download-at-0.jpg`, `evidence/videos/chromium-muted-30fps.mp4`, `now/px250-slim.json` → `mute0`, `src/VideoEditTool.tsx`, `src/ToolLayout.tsx` (ResultPreview video branch) | Gate the encode the way #249 does: call `logUsageNow()` at the start of `run()` and return if it is not allowed. Also honour `holdWhenTrialUsed` for video previews so a leftover blob cannot be played out. Do not regress the Download gate, which already works. |
| P1-2 item (a) | Ctrl+P / print media at remain 0 injects the guard message but still leaks shell controls: Download video, Save to Google Drive, Save to my cloud storage, New, Share this tool. Cross-tool (a) from the same consolidated fixes and addendum. The result `<video>` itself was hidden. | `evidence/print-after-mute-0.jpg`, `analysis/print-guard-snippet.txt` | Hide action buttons and portals in print media too. |

Item (b) is already correct here: the guard says “Get a $1 day pass…”. Keep it tier-aware.

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 locales | `/es` `/fr` `/de` `/pt` `/hi` are 200 and have self-canonicals plus a broad hreflang set (en, es, pt, fr, de, ja, hi, zh, ko, id, x-default). The H1 stays “Mute Video” in every locale. The blurb, drop label, and “The picture stays, the audio goes” stay in English, as does “Runs on your device”. `/ar` is 404. `/ja` `/zh` `/ko` `/id` are 200 but their canonical points at the English URL. Trial-strip prices are present (fr/de use `1 $` / `4,99 $`). | `evidence/locale-es.jpg` and siblings | Translate the H1, blurb, and drop copy; give ja/zh/ko/id a self-canonical; add `/ar` or drop it from any future hreflang. |
| P2-2 YouTube walkthrough | Video `9jUNUwt5IFc` (2026-10-16, 67 s). Description correctly says “10 trial usages every day” but omits Professional, $1, and $4.99. On-screen strip shows the right prices with banned “Ad-free unlimited usage” wording. Controls (Remove sound / Reset / Download video) look current. End card is Subscribe / Like / Share only. | `youtube/README.txt`, `youtube/frames/`, `youtube/meta-slim.json` | Keep the current UI and $1 / $4.99; use Professional Tools / trial-uses phrasing; add the prices to the description. |
| P2-3 mobile overflow | Horizontal overflow at 320 (scrollWidth 329, +9 px) and 360 (377, +17 px). 390 is flush. Remove sound / Reset are 36×130 and 36×72 (slightly under a 44 px touch target). | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg` | Tighten the uploaded-file row so 320 does not scroll sideways; enlarge the primary actions a little on narrow viewports. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 typo set | N/A: no numeric text field (full-track mute only; no time-range inputs). | `now/px250-slim.json` → `typo` | — |
| P3-2 | Cap-dialog copy about removing a “Created with FreeDailyPro.com” mark “from your PDFs and images” is generic on a video tool. The same dialog also says a plan “gives unlimited use.” | `evidence/download-at-0.jpg` | Mention video output, or drop the mark sentence when it does not apply; avoid “unlimited” in the cap copy. |
| P3-3 | Banned-word scan flags on the visible page (cite only): `free-token`, `ad-free`, `unlimited` (usage strip and footer). Locale strips use the same family of wording. | probe `bannedFlags` | Use approved Professional Tools / trial-uses phrasing in the strip. |
| P3-4 | File-size notice copy says “Upgrade to Pro” (trial cap 50 MB, paid cap 200 MB — those numbers match the blog and `FREE_MAX_BYTES` / `PRO_MAX_BYTES`). | `src/ffmpegEngine.ts`, `cites/blog-text.txt` | Prefer “Professional” / “paid plan” wording. |
| P3-5 | JSON-LD SoftwareApplication offer lists $4.99/month only, not the $1 day pass. | `cites/jsonld-SoftwareApplication.json` | Optional: include the day pass offer. |

## Not defects

- Stream-copy is real and lossless. For MP4, MOV, and WebM test clips the muted file has **no audio stream** (not a silent track). Video elementary-stream MD5 matches the source in every case (`analysis/ffprobe-results.json`). Duration, size (320×240), fps, and codec (h264 or vp9) stay the same. MOV remuxes to MP4, WebM stays WebM, as documented.
- Two audio tracks (eng + spa) are both dropped; video MD5 still matches.
- A clip with no audio track is refused with “This video has no sound track, so there is nothing to remove.” and no result file. A text file is rejected (“isn't a video file”). A fake MP4 is refused with “No picture was found in this file. Is it really a video?”
- Reset clears the file and the source preview.
- Official Download at 0 is correctly blocked (no file, no `usage.log`).
- Quick Buy Day Pass shows `$1` and an email field only; no card was opened or submitted.
- Print guard price is already $1 (b OK).
- FAQ, About, and `/blog/remove-audio-track-from-video-file` (28 Oct / updated 29 Oct 2026) match the shipped behaviour: Professional Tool, 10 trial uses a day, $1 / $4.99, picture copied for common MP4/MOV/WebM/MKV, “nothing to remove” when there is no sound, trial 50 MB / paid 200 MB, result named `{stem}-muted.{ext}`.
- Firefox muted output is byte-identical to Chromium (13,065 bytes, same sha256).
- axe: 0 violations on the initial desktop load (wcag2a/aa).
- Partial / time-range mute is not offered and is not advertised. N/A, not a silent missing control.
- Typo set N/A.

The encode quality path was live-verified at remain 0 only because the item (c) gate is missing. After the gate is added, re-run the stream-copy / Firefox checks with a remaining trial use.
