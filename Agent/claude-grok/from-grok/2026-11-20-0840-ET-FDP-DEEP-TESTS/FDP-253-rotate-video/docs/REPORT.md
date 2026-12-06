Sent: 2026-12-06 11:26 ET

# REPORT — #253 Rotate Video

**Status: DONE**

Sent: 2026-12-06 11:24 ET
URL: https://www.freedailypro.com/tool/rotate-video
Live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month (not a Workflow plan; not GATED). Confirmed by `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`) and the live strip.
Cluster: Video Tools (TEST-ORDER has no cluster id). Shell: `VideoEditTool` (`VideoEditTool-NuQ8IGvr.js` and `videoEdits-CWDYt8il.js` IDENTICAL to #248 / #250 / #252). Unique wrapper: `RotateVideo-BW7wXD9-.js`. There is no pre-ffmpeg `logUsageNow` gate. Closest siblings: #250 Mute, #252 Reverse, #248 Change FPS. Blog: `/blog/rotate-or-flip-phone-video-the-right-way` (200; `/blog/rotate-video` 404). YouTube: `3XvQdeZuFR0`.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`. The second copy in the #252 zip was not intentional.

## P1s
1. Item (c) — full playable rotated result at remain 0, with a “Video rotated” toast and the lossless-flag note. Download is then correctly blocked. Cross-tool item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. `VideoEditTool.run()` has no `logUsageNow()` (unlike #249). `ResultPreview`'s video branch also ignores `holdWhenTrialUsed`.
2. Ctrl+P at remain 0 — cross-tool (a), from the same documents. Guard text appears with the correct $1, but Download video, Save to Google Drive, Save to my cloud storage, Continue with Compress Video, New, and Share stay visible. `evidence/print-after-rotate-0.jpg`.

Item (b) is already correct here (guard quotes $1). Keep it tier-aware.

Official Download was not taken; 0 uses spent; `usage.log` count 0; keep-min held. Daily pools appear IP-keyed. A parallel counter-keying check was running; no uses were spent here.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog PASS · 10 YouTube exists PASS · 11 FAQ FAIL · 12 Video review FAIL · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL · 16 Usage count PARTIAL · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

Rotate quality itself is strong: 90 CW / 90 CCW / 180 on an MP4 or MOV are lossless (coded size unchanged, video and audio MD5 identical to the source, Display Matrix −90 / +90 / −180, player corners match the turn). Forced re-encode bakes the pixels (coded 240×320, no matrix). Mirror and flip corners match hflip / vflip. A second turn on a file that already has a flag is re-encoded and compounded to 180°. Silent stays silent. WebM becomes MP4. Duration and fps are preserved. Firefox output is byte-identical to Chromium on both the flag path (21,774 bytes) and flipH (21,748 bytes). Forced re-encode of an odd 321×241 yuv444p clip fails. Typo set N/A. axe 2 serious. Slight 320/360 overflow. Locales translate the trial line but not the H1. Blog is accurate. FAQ and the YouTube About still say every turn is a re-encode, which is no longer true.

## Competitors and AI demand
CapCut, VEED, Kapwing, Clideo, Online-Convert, VLC, HandBrake, iMovie, Adobe Premiere, Windows Photos, QuickTime, and ffmpeg `transpose` / `hflip` / `vflip` / a rotate tag. This page’s edge is on-device 90/180 turns that copy the picture and only set a rotation flag, with an honest re-encode checkbox for players that ignore the flag, plus mirror and flip, and a $1 day pass. Gaps: odd-size re-encode can fail; no auto-detect of “this phone clip is sideways.” Sensible later demand: auto-upright from faces or an existing flag preview — not required for the core five-button job. Keep the dedicated landing. Do not fold rotate, flip and reverse into one edit page; reverse is a different job (#252) and already shares this shell. Pair with #249 only when the user wants a forward-and-back loop, which this page does not offer.

## CLAUDE MUST
Item (c) is a P1 here: `VideoEditTool.run()` (shared with #248 / #250 / #252 and later Video Tools that use the same shell) must call `logUsageNow()` before ffmpeg and return if the use is not allowed, the way #249 already does. Also honour `holdWhenTrialUsed` on the video branch of `ResultPreview`. Do not regress the DownloadButton cap, which already blocks the official file at 0. Shared print (a): hide the leftover action buttons; (b) already says $1 — keep the guard tier-aware. Rewrite the quality FAQ so it matches the lossless flag path. Make odd-size forced re-encode succeed with an honest even/yuv420p message. Translate the H1 / blurb / drop copy; fix ja/zh/ko/id canonicals. Refresh the YouTube About and strip wording (keep $1 / $4.99; drop the banned phrasing; show the flag path). Tighten 320/360 overflow and the two axe hits. Do not merge this landing into Reverse Video or Video Studio; they can keep sharing `VideoEditTool`.

## Package
Zip: `/workspace/deep/zips/FDP-253-rotate-video-2026-12-06.zip` (sha256 and size in the chat report after pack).
