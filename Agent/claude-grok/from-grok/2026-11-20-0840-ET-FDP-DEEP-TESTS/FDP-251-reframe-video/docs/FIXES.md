Sent: 2026-12-06 11:10 ET

Sent: 2026-12-06 11:06 ET

# FIXES — #251 Reframe & Resize Video (live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. Live `usage.check` returns `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. The trial strip and cap dialog show `$1` / `$4.99`. The page is not a Workflow plan and is not GATED. JSON-LD SoftwareApplication lists $4.99/month only (no $1 day pass). Every fresh context, including Firefox, opened at remain 0 (IP-keyed pool). Official Download was not taken (0 uses spent; `usage.log` count 0; keep-min held).

This page is **not** the `VideoEditTool` shell used by #248 / #250. It is `ReframeVideo.tsx` plus the shared Video Studio reframe suite. `reframe-7qvxdBee.js`, `ReframePanel-sbxf_dky.js`, `CropBox-DOn5H6iy.js`, `cropMath-BmlooQIa.js` and `media-74oVfq-v.js` (`useMediaJob`) are IDENTICAL to #245. `useMediaJob.run()` does not call `logUsageNow()`. `FileDropZone` is `gateAtDownload`. At remain 0, Reframe video produced a full playable result. Item (c) is a P1 here, as on #247/#248/#250, not a pass as on #249.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (c) | At remain 0, Reframe video still runs, toasts “Video reframed”, and shows a playable muted-or-not result `<video>` (default 9:16 blur: 1080×1920, 2.000 s, controls, not locked). Remain stays 0; no `usage.log`. Official Download then opens the Professional cap dialog ($4.99 monthly, $1 day pass) and does not save a file (`logDelta` 0). Cross-tool item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. `ResultPreview` defaults `holdWhenTrialUsed` to true, but the video branch never honours it. Same in Firefox (byte-identical 181,605-byte MP4, sha256 `0d73211fc8d88f0acab265be4201565f5bc593ab4f3d391e1c3632e9c54dde80`). | `evidence/after-reframe-0.jpg`, `evidence/download-at-0.jpg`, `evidence/videos/chromium-916-blur.mp4`, `now/px251-part1.json` → `reframe0`, `src/ReframeVideo.tsx`, `src/media.ts` | Gate the encode: call `logUsageNow()` at the start of `useMediaJob.run()` (this also covers #245 Studio jobs that share the hook) and return if it is not allowed. Honour `holdWhenTrialUsed` for video previews. Do not regress the Download gate, which already works. |
| P1-2 item (a) | Ctrl+P / print media at remain 0 injects the guard message but still leaks shell controls: Download video, Save to Google Drive, Save to my cloud storage, New, Share this tool. Cross-tool (a) from the same consolidated fixes and addendum. The result `<video>` itself was hidden. | `evidence/print-after-reframe-0.jpg`, `analysis/print-guard-snippet.txt` | Hide action buttons and portals in print media too. |

Item (b) is already correct here: the guard says “Get a $1 day pass…”. Keep it tier-aware.

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 locales | `/es` `/fr` `/de` `/pt` `/hi` are 200 with self-canonicals and a broad hreflang set (en, es, pt, fr, de, ja, hi, zh, ko, id, x-default). The H1 stays “Reframe & Resize Video” in every locale; the blurb and drop copy stay in English. `/ar` is 404. `/ja` `/zh` `/ko` `/id` are 200 but their canonical points at the English URL. Trial-strip prices are present (fr/de use `1 $` / `4,99 $`). | `evidence/locale-es.jpg` and siblings | Translate the H1, blurb, and drop copy; give ja/zh/ko/id a self-canonical; add `/ar` or drop it from any future hreflang. |
| P2-2 no walkthrough or blog | There is no YouTube embed, no VideoObject, and no sitemap `video:` child on this URL. There is no `/blog/reframe-video` (404). `/blog/resize-crop` is a 200 post for the **image** Resize & Crop tool and does not mention this page. | `youtube/README.txt`, `cites/blog-resize-crop.html`, live page | Add a Professional walkthrough ($1 / $4.99, 10 trial uses/day, current presets and fit modes) and a dedicated guide that links here. |
| P2-3 typo / parse copy | Custom width/height correctly block 4.200, 1e9, 10-20, 49,99, -1 and 7.5 (button disabled). 1e9 shows the 3840-pixel ceiling. `10-20` and `49,99` are coerced to 0 by `num()` and then show “Each side must be at least 64 pixels” instead of “Type a width and a height in pixels.” 63 snaps silently to a 64×64 result with no alert (even-then-min). The fields keep the typed odd values (321, 241) while “Result: 322 x 242” is shown, which is good, but there is no “made even” hint. | `now/px251-part1.json` → `typo`, `now/px251-rest.json` → `sizeCaps`, `src/media.ts` `num()`, `src/reframe.ts` `checkCustomSize` | Keep the even/min/max rules; show a parse error for `10-20` / `49,99`, and a short “will be saved as N×M (even)” note when the typed size is rounded. |
| P2-4 mobile overflow | Horizontal overflow at 320 (scrollWidth 329, +9 px) and 360 (377, +17 px). 390 is flush. Reframe video / Reset are 36 px tall. Preset chips are 46 px tall and wrap. | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg` | Tighten the uploaded-file / preview row so 320 does not scroll sideways; enlarge the primary actions a little on narrow viewports. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Document title is `Resize Video for TikTok, Reels & Shorts - 9:16, 1:1` with no “\| FreeDailyPro” suffix (unlike sibling video tools). | live `<title>` | Add the site name. |
| P3-2 | Cap-dialog copy about removing a “Created with FreeDailyPro.com” mark “from your PDFs and images” is generic on a video tool. The same dialog says a plan “gives unlimited use.” | `evidence/download-at-0.jpg` | Mention video output, or drop the mark sentence when it does not apply; avoid “unlimited” in the cap copy. |
| P3-3 | Banned-word scan flags on the visible page (cite only): `free-token`, `ad-free`, `unlimited` (usage strip and footer). | probe `bannedFlags` | Use approved Professional Tools / trial-uses phrasing in the strip. |
| P3-4 | JSON-LD SoftwareApplication offer lists $4.99/month only, not the $1 day pass. There is no VideoObject (correct, because there is no walkthrough). | `cites/jsonld-SoftwareApplication.json` | Optional: include the day pass offer. |
| P3-5 | A leftover “isn't a video file” toast was still visible during the later fake-file error. The fake file itself is refused with a generic unsupported-codec message. | `now/px251-rest.json` → `fake` | Clear stale toasts when a new file is chosen. |
| P3-6 | A 50 MB / 200 MB file-size cap exists in `checkFileSize` (and the button disables when over). A ~50 MB clip was not generated in this guest run; custom pixel caps (64–3840, 4K area, “larger than 1080p” warning) were live-tested instead. | `src/ffmpegEngine.ts` | Optional live check of the byte cap when a remaining use is available. |

## Not defects

- Output quality matches the FAQ and `planReframe`: always a re-encoded MP4, `libx264 veryfast CRF 21`, `setsar=1`, `format=yuv420p`. ffprobe on the in-page blobs (`analysis/ffprobe-results.json`):
  - 9:16 blur: 1080×1920, SAR 1:1, DAR 9:16, 2.000 s, 30 fps, 60 frames, AAC audio preserved (88 packets, 2.000 s).
  - 1:1 bars: 1080×1080, DAR 1:1, audio preserved.
  - 16:9 from a 240×320 portrait: 1920×1080, DAR 16:9, 1.000 s, audio preserved.
  - 4:5 crop (window nudged with arrow keys): 1080×1350, DAR 4:5, 25 fps kept, audio preserved.
  - Custom 321×241 (odd yuv444p source) → 322×242 even yuv420p, DAR 161:121, audio preserved.
  - Silent source → 1080×1080, no audio stream (`-map 0:a?`).
- Firefox 9:16 blur is byte-identical to Chromium (181,605 bytes, same sha256).
- Reset clears the file and preview. A text file is rejected. A fake MP4 does not produce a result.
- Official Download at 0 is correctly blocked (no file, no `usage.log`).
- Quick Buy Day Pass shows `$1` and an email field only; no card was opened or submitted.
- Print guard price is already $1 (b OK).
- FAQ matches the shipped behaviour (three fit modes, platform sizes, custom 64–3840 even, 4K area cap, CRF 21).
- axe: 0 violations on the initial desktop load (wcag2a/aa).
- Time-range controls are N/A (this is a full-clip reframe). AI subject tracking is not offered and is not advertised.

The encode path was live-verified at remain 0 only because the item (c) gate is missing. After the gate is added, re-run stream checks with a remaining trial use. Do not spend uses on a retry while the counter-keying check is running in parallel.
