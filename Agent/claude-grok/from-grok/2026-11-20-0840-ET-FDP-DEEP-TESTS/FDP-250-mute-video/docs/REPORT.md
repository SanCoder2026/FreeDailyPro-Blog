Sent: 2026-12-06 11:00 ET

# REPORT — #250 Mute Video

**Status: DONE**

Sent: 2026-12-06 10:59 ET
URL: https://www.freedailypro.com/tool/mute-video
Live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month (not a Workflow plan; not GATED). Confirmed by `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`) and the live strip.
Cluster: Video Tools (TEST-ORDER has no cluster id). Dedicated mute tool. Shared shell `VideoEditTool-NuQ8IGvr.js` and `videoEdits-CWDYt8il.js` are IDENTICAL to #248 change-video-fps. `ffmpegEngine` / `ToolPage` / `UsageAndUpgradeStrip` are IDENTICAL to #249. Closest siblings: #247 Add Audio to Video (inverse job), Extract Audio, Trim & Cut, #245 Video Studio. Blog: `/blog/remove-audio-track-from-video-file` (not `/blog/mute-video`, which is 404). YouTube: `9jUNUwt5IFc`.

## P1s
1. Item (c) — full playable muted result at remain 0, with a “Sound removed” toast. Download is then correctly blocked. Cross-tool item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. This is the #247/#248 pattern, not the #249 `logUsageNow`-before-ffmpeg pass. `ResultPreview`'s video branch also ignores `holdWhenTrialUsed`.
2. Ctrl+P at remain 0 — cross-tool (a), from the same documents. Guard text appears with the correct $1, but Download video, Save to Google Drive, Save to my cloud storage, New, and Share stay visible. `evidence/print-after-mute-0.jpg`.

Item (b) is already correct here (guard quotes $1). Keep it tier-aware.

Official Download was not taken; 0 uses spent; `usage.log` count 0; keep-min held. Daily pools appear IP-keyed.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog PASS · 10 YouTube exists PASS · 11 FAQ PASS · 12 Video review FAIL · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL · 16 Usage count PARTIAL · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

Mute quality itself is strong: `-c:v copy -an` is lossless (video MD5 matches the source on MP4, MOV→MP4, and WebM); the audio stream is absent, not replaced with silence; both tracks of a dual-audio clip go; a no-audio clip is refused cleanly; Firefox output is byte-identical to Chromium. Partial / time-range mute is N/A. Typo set N/A. axe 0 violations. Slight 320/360 overflow. Locales translate the trial line but not the H1 or drop copy; `/ar` 404; ja/zh/ko/id canonicalise to English.

## Competitors and AI demand
CapCut, Clipchamp, VEED, Kapwing, Clideo, LosslessCut, HandBrake, VLC, iMovie, Shotcut, and ffmpeg `-an` / `-c copy`. This page’s edge is on-device, often lossless, with an honest “nothing to remove” check and a $1 day pass. Gaps: no time-range mute, no “silence this segment,” no music-vs-voice isolation. Sensible later demand: mute only a range, or drop background noise / music while keeping speech — not required for the core full-track job. Keep the landing page; pair it with #247 Add Audio and Extract Audio rather than folding it only into #245 Video Studio unless Studio gets a real mute step.

## CLAUDE MUST
Item (c) is a P1 here: `VideoEditTool.run()` (shared with #248 and later Video Tools that use the same shell) must call `logUsageNow()` before ffmpeg and return if the use is not allowed, the way #249 already does. Also honour `holdWhenTrialUsed` on the video branch of `ResultPreview`. Do not regress the DownloadButton cap, which already blocks the official file at 0. Shared print (a): hide the leftover action buttons; (b) already says $1 — keep the guard tier-aware. Translate the H1 / blurb / drop copy; fix ja/zh/ko/id canonicals. Refresh the YouTube description and strip wording (keep $1 / $4.99; drop “ad-free unlimited”). Tighten 320/360 overflow.

## Package
Zip: `/workspace/deep/zips/FDP-250-mute-video-2026-12-06.zip` (sha256 and size in the chat report after pack).
