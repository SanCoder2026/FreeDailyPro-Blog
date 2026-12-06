Sent: 2026-12-06 11:35 ET

# REPORT — #254 Trim & Cut

**Status: DONE**

Sent: 2026-12-06 11:33 ET
URL: https://www.freedailypro.com/tool/trim-video
Live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month (not a Workflow plan; not GATED). Confirmed by `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`) and the live strip.
Cluster: Video Tools (TEST-ORDER has no cluster id). Shell: **its own** — `TrimVideo.tsx` + `operations.ts` (`trimVideoSegment`, `mergeVideos`). Not `VideoEditTool`, not `useMediaJob`. No pre-ffmpeg `logUsageNow` gate. Closest siblings: #249 Merge Videos, #252 Reverse, #253 Rotate. Blog: `/blog/trim-video` (200). YouTube: `0MNpfjMKweo`.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1s
1. Item (c) — full trimmed result at remain 0, with a “1 segment(s) trimmed!” toast and a Download Segment 1 blob. Merge at 0 also produces a result. Download (and Download Merged) are then correctly blocked. Cross-tool item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. `processAllSegments` / `recutExact` / `mergeAndDownload` have no `logUsageNow()` (unlike #249's own shell).
2. Ctrl+P at remain 0 — cross-tool (a), from the same documents. Guard text appears with the correct $1, but Download Segment 1, Drive, cloud, Continue with Rotate Video, Trim All Segments, New, Share, Loop preview, and Set start/end stay visible. `evidence/print-after-trim-0.jpg`.

Item (b) is already correct here (guard quotes $1). Keep it tier-aware.

Official Download was not taken; 0 uses spent; `usage.log` count 0; keep-min held. Daily pools appear IP-keyed. A parallel counter-keying check was running; no uses were spent here.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog PARTIAL · 10 YouTube exists PASS · 11 FAQ FAIL · 12 Video review FAIL · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL · 16 Usage count PARTIAL · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

Trim quality itself is strong on CFR clips: Exact 1.5–3.5 is frame-accurate (2.000 s, first frame green, 440 Hz then 880 Hz). Fast is a real stream-copy that starts at the earlier key frame (red / 220 Hz, ~3.57 s) and says so. Two segments plus in-page merge work. Short, silent, WebM and MOV Exact cuts work. Firefox Exact output is byte-identical to Chromium (35,999 bytes). VFR is the weak point (video 0.500 s vs audio 1.500 s). Arrow-key frame nudges are swallowed by 0.1 s rounding. End past the duration is not flagged. Typo set is otherwise solid. axe 0. Slight 320/360 overflow. H1 is translated on several locales; blurb stays English. Blog describes the modes and 10/50/200 but omits $1 / $4.99. FAQ Q1 still claims every trim is a lossless Fast cut. YouTube is titled as a “Free” walkthrough.

## Competitors and AI demand
CapCut, VEED, Kapwing, Clideo, LosslessCut, Avidemux, Shotcut, iMovie, Adobe Premiere, VLC, and ffmpeg `-ss` / `-t` / `-c copy`. This page’s edge is on-device multi-segment trim with an honest Exact vs Fast choice, a key-frame fallback, in-page merge, and a $1 day pass. Gaps: VFR accuracy, no silence / pause detection, no auto-highlight of “the interesting parts.” Sensible later demand: auto-cut silence or suggest highlight segments — not required for the core typed-time job. Keep the dedicated landing. The in-page merge is the right split from #249 Merge Videos (same recording vs mixed sources). Do not fold this only into #245 Video Studio unless Studio gets a real multi-segment trim step.

## CLAUDE MUST
Item (c) is a P1 here: `processAllSegments` (and `recutExact` / `mergeAndDownload`) must call `logUsageNow()` before ffmpeg and return if the use is not allowed, the way #249 already does on its own shell. Do not regress the DownloadButton cap, which already blocks the official file at 0. Shared print (a): hide the leftover action buttons; (b) already says $1 — keep the guard tier-aware. Rewrite FAQ Q1 so it matches Exact (default) vs Fast. Fix VFR so picture and sound cover the same window. Make Arrow-key nudges move the handles. Reject or clamp an end past the duration. Translate the blurb / drop copy; fix ja canonicals. Add Professional / $1 / $4.99 to the blog. Refresh the YouTube title and description (drop “free tool” wording; keep 10 trial uses/day and add $1 / $4.99). Tighten 320/360 overflow. Do not merge this landing into Video Studio or into #249; they already have a clean split.

## Package
Zip: `/workspace/deep/zips/FDP-254-trim-video-2026-12-06.zip` (sha256 and size in the chat report after pack).
