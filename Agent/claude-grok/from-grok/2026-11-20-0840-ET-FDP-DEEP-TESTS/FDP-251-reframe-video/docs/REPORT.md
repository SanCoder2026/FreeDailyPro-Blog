Sent: 2026-12-06 11:10 ET

# REPORT — #251 Reframe & Resize Video

**Status: DONE**

Sent: 2026-12-06 11:06 ET
URL: https://www.freedailypro.com/tool/reframe-video
Live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month (not a Workflow plan; not GATED). Confirmed by `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`) and the live strip.
Cluster: Video Tools (TEST-ORDER has no cluster id). Dedicated reframe tool. It is **not** the `VideoEditTool` shell of #248/#250. Shared with #245 Video Studio: `reframe.ts`, `ReframePanel`, `CropBox`, `cropMath`, and `useMediaJob` (`media-74oVfq-v.js`) — all IDENTICAL hashes. Unique wrapper: `ReframeVideo-r621SN7a.js`. Closest siblings: #245 Video Studio (same reframe step), Resize & Crop (images), Trim & Cut. Blog: none for this slug (`/blog/reframe-video` 404; `/blog/resize-crop` is the image tool). YouTube: none.

## P1s
1. Item (c) — full playable reframed result at remain 0, with a “Video reframed” toast. Download is then correctly blocked. Cross-tool item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. `useMediaJob.run()` has no `logUsageNow()` (unlike #249). `ResultPreview`'s video branch also ignores `holdWhenTrialUsed`.
2. Ctrl+P at remain 0 — cross-tool (a), from the same documents. Guard text appears with the correct $1, but Download video, Save to Google Drive, Save to my cloud storage, New, and Share stay visible. `evidence/print-after-reframe-0.jpg`.

Item (b) is already correct here (guard quotes $1). Keep it tier-aware.

Official Download was not taken; 0 uses spent; `usage.log` count 0; keep-min held. Daily pools appear IP-keyed. A parallel counter-keying check was running; no uses were spent here.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog FAIL · 10 YouTube exists FAIL · 11 FAQ PASS · 12 Video review N/A · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL · 16 Usage count PARTIAL · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

Reframe quality itself is strong: 9:16 / 1:1 / 4:5 / 16:9 and custom sizes all matched ffprobe (resolution, SAR 1:1, DAR, duration, fps); audio is preserved when present and omitted when absent; odd 321×241 became even 322×242 yuv420p; crop window + arrow nudge worked; Firefox 9:16 output is byte-identical to Chromium. Typo set disables the button, with copy nits on unparseable values. axe 0 violations. Slight 320/360 overflow. Locales translate the trial line but not the H1. No walkthrough and no dedicated blog.

## Competitors and AI demand
CapCut auto-reframe, Adobe Premiere / Sensei, VEED, Kapwing, Canva, Runway, HandBrake, iMovie, and ffmpeg `scale`/`pad`/`crop`. This page’s edge is on-device reframe with honest blur / bars / crop, typed custom sizes (even, 64–3840, 4K area cap), and a $1 day pass. The obvious later demand is AI auto-reframe / subject or face tracking so a talking-head 16:9 can become 9:16 without dragging the window; that is not required for the core job. Keep the dedicated landing (SEO for Shorts / Reels / TikTok and custom sizes). Do not fold it only into #245 Video Studio; they already share the same reframe suite, which is the right split (Studio = pipeline, this page = one job).

## CLAUDE MUST
Item (c) is a P1 here. `useMediaJob.run()` (shared with #245 Video Studio) must call `logUsageNow()` before ffmpeg and return if the use is not allowed, the way #249 already does on its own shell. Also honour `holdWhenTrialUsed` on the video branch of `ResultPreview`. Do not regress the DownloadButton cap, which already blocks the official file at 0. Shared print (a): hide leftover action buttons; (b) already says $1 — keep the guard tier-aware. Translate the H1 / blurb / drop copy; fix ja/zh/ko/id canonicals. Add a YouTube walkthrough and a dedicated blog that state Professional 10/day, $1, and $4.99 and show the current presets and fit modes. Tighten typo / even-rounding messages and 320/360 overflow.

## Package
Zip: `/workspace/deep/zips/FDP-251-reframe-video-2026-12-06.zip` (sha256 and size in the chat report after pack).
