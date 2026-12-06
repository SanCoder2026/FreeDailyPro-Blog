Sent: 2026-12-06 11:45 ET

# REPORT — #255 Video Speed Changer

**Status: DONE**

Sent: 2026-12-06 11:43 ET
URL: https://www.freedailypro.com/tool/video-speed-changer
Live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month (not a Workflow plan; not GATED). Confirmed by `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`) and the live strip.
Cluster: Video Tools (TEST-ORDER row 292). Shell: **VideoEditTool** — `VideoSpeed.tsx` + `planSpeed` / `atempoChain` in `videoEdits.ts`. Not `useMediaJob`. No pre-ffmpeg `logUsageNow` in `run()`. Closest siblings: #248 Change Video FPS, #250 Mute, #252 Reverse, #253 Rotate (same shell); #71 Audio Speed Changer is the audio counterpart. Blog: none (404). YouTube: `kJRTfIjQrFA`.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1s
1. Item (c) — full sped-up result at remain 0, with a “Speed changed” toast and a Download video blob. Download is then correctly blocked. Cross-tool item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. `VideoEditTool.run()` has no `logUsageNow()`.
2. Ctrl+P at remain 0 — cross-tool (a), from the same documents. Guard text appears with the correct $1, but Download video, Drive, cloud, New and Share stay visible. `evidence/print-after-speed-0.jpg`.

Item (b) is already correct here (guard quotes $1). Keep it tier-aware.

Official Download was not taken; 0 uses spent; `usage.log` count 0; keep-min held. Daily pools appear IP-keyed. A parallel counter-keying check was running; no uses were spent here.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog FAIL · 10 YouTube exists PASS · 11 FAQ PASS · 12 Video review PARTIAL · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL · 16 Usage count PARTIAL · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

The engine does what the page claims. A 440 Hz tone stays 440 Hz at every tested speed, including 3× and 4× `atempo` chains. Video duration and frame count follow source/speed; output fps stays at the source rate (capped at 60). Slow motion holds frames (9 unique hashes stay 9; colour runs scale 4×) instead of inventing in-between pictures, which matches the FAQ. Presets and a 0.05-step slider work; there is no typable speed field, and the range clamps out-of-range values. Silent, WebM and MOV 2× work. Firefox 2× is byte-identical to Chromium (20,605 bytes). Fake and not-a-video messages work. axe 0. Slight 320/360 overflow. H1 is not translated. There is no blog post. The walkthrough is current and already shows $1 / $4.99 on screen; the description text only mentions 10 trial usages.

## Competitors and AI demand
CapCut, VEED, Kapwing, Clideo, VLC, Adobe Premiere, DaVinci, iMovie, Shotcut, and ffmpeg `setpts` / `atempo` (or `rubberband`). This page’s edge is on-device 0.25×–4× with honest pitch-preserving audio, a frame-rate cap, and a clear “we do not invent slow-mo frames” story, plus a $1 day pass. The obvious later demand is smooth AI slow motion (frame interpolation, or optical flow) for 24/30 fps clips — not required for the core speed job, and the FAQ already points people at high-frame-rate footage. Keep the dedicated landing. Do not fold this only into #245 Video Studio unless Studio gets a real speed step. #71 Audio Speed Changer remains the right audio-only sibling; GIF speed lives on gif-editor.

## CLAUDE MUST
Item (c) is a P1 here: `VideoEditTool.run()` must call `logUsageNow()` before ffmpeg and return if the use is not allowed (shared with #248, #250, #252, #253). Do not regress the DownloadButton cap, which already blocks the official file at 0. Shared print (a): hide the leftover action buttons; (b) already says $1 — keep the guard tier-aware. Add a blog post that matches the live tool (0.25×–4×, pitch kept, frame-hold slow-mo, fps cap, Professional / 10 trial uses/day / $1 / $4.99). Translate the H1, blurb and drop copy; fix ja canonicals. Tighten 320/360 overflow. Optionally add $1 / $4.99 to the YouTube description (the on-screen UI already shows them). Keep the dedicated landing; do not merge it only into Video Studio or into #71. Smooth AI slow motion is later demand, not required for the core typed-speed job.
