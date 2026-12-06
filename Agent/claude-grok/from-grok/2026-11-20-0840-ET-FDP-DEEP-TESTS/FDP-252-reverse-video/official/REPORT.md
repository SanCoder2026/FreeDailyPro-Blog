Sent: 2026-12-06 11:18 ET

# REPORT — #252 Reverse Video

**Status: DONE**

Sent: 2026-12-06 11:16 ET
URL: https://www.freedailypro.com/tool/reverse-video
Live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month (not a Workflow plan; not GATED). Confirmed by `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`) and the live strip.
Cluster: Video Tools (TEST-ORDER has no cluster id). Shell: `VideoEditTool` (`VideoEditTool-NuQ8IGvr.js` and `videoEdits-CWDYt8il.js` IDENTICAL to #248 / #250). Unique wrapper: `ReverseVideo-TzjI29XN.js`. There is no pre-ffmpeg `logUsageNow` gate. Closest siblings: #250 Mute Video, #248 Change Video FPS, #249 Merge Videos (for a forward-and-back loop). Blog: `/blog/play-video-clip-backwards-for-effects` (200; `/blog/reverse-video` 404). YouTube: `1hAwFEuYcB8`.

## P1s
1. Item (c) — full playable reversed result at remain 0, with a “Video reversed” toast. Download is then correctly blocked. Cross-tool item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. `VideoEditTool.run()` has no `logUsageNow()` (unlike #249). `ResultPreview`'s video branch also ignores `holdWhenTrialUsed`.
2. Ctrl+P at remain 0 — cross-tool (a), from the same documents. Guard text appears with the correct $1, but Download video, Save to Google Drive, Save to my cloud storage, New, and Share stay visible. `evidence/print-after-reverse-0.jpg`.

Item (b) is already correct here (guard quotes $1). Keep it tier-aware.

Official Download was not taken; 0 uses spent; `usage.log` count 0; keep-min held. Daily pools appear IP-keyed. A parallel counter-keying check was running; no uses were spent here.

The memory-cap message was source-reviewed, not live-hit. That does not block the tool report.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog PASS · 10 YouTube exists PASS · 11 FAQ PASS · 12 Video review FAIL · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL · 16 Usage count PARTIAL · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

Reverse quality itself is strong on CFR clips: picture and sound reverse together and match the claim (first/last frame md5 swap is pixel-identical; audio 440→880 Hz becomes 880→440 Hz; PCM correlation vs reversed source is 1.0). Duration and fps are preserved (60 frames at 30 fps, video 2.000 s). Silent clips stay silent. WebM and MOV become a playable MP4. 480p shrinks 720p to 854×480. Firefox output is byte-identical to Chromium (36,023 bytes). VFR is the weak point (45 frames / 2.867 s → 89 frames / 2.967 s CFR 30). Typo set N/A. Boomerang N/A (FAQ points to Merge Videos). axe 0 violations. Slight 320/360 overflow. Locales translate the trial line but not the H1. Blog is accurate. YouTube exists but the strip wording and description do not fully match the live Professional tier.

## Competitors and AI demand
CapCut, VEED, Kapwing, Clideo, Online-Convert, CloudConvert, VLC, Adobe Premiere, iMovie, Shotcut, and ffmpeg `reverse` / `areverse`. This page’s edge is on-device reverse of picture and sound together, an honest 480p memory option and piece-budget limit, and a $1 day pass. Gaps: no in-tool boomerang (intentionally deferred to #249 Merge Videos), no pre-run max-length estimate, VFR not faithfully preserved, no repair of join clicks on long chunked clips. Sensible later demand: a one-click forward-and-back loop that hands off to Merge, or a quieter join on chunked reverses — not required for the core short-clip job. Keep the dedicated landing; pair it with #249 Merge Videos rather than folding it only into #245 Video Studio unless Studio gets a real reverse step.

## CLAUDE MUST
Item (c) is a P1 here: `VideoEditTool.run()` (shared with #248 / #250 and later Video Tools that use the same shell) must call `logUsageNow()` before ffmpeg and return if the use is not allowed, the way #249 already does. Also honour `holdWhenTrialUsed` on the video branch of `ResultPreview`. Do not regress the DownloadButton cap, which already blocks the official file at 0. Shared print (a): hide the leftover action buttons; (b) already says $1 — keep the guard tier-aware. Translate the H1 / blurb / drop copy; fix ja/zh/ko/id canonicals and the English hreflang set. Refresh the YouTube description and strip wording (keep $1 / $4.99; drop the banned phrasing). Preserve or document VFR behaviour. Tighten 320/360 overflow. Do not add an in-tool boomerang that conflicts with the Merge Videos handoff unless product wants both.

## Package
Zip: `/workspace/deep/zips/FDP-252-reverse-video-2026-12-06.zip` (sha256 and size in the chat report after pack).
