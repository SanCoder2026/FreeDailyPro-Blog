Sent: 2026-12-06 10:44 ET

# REPORT — #248 Change Video Frame Rate

**Status: DONE**

Sent: 2026-12-06 10:43 ET
URL: https://www.freedailypro.com/tool/change-video-fps
Live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month (not a Workflow plan; not GATED). Confirmed by `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`) and the live strip.
Cluster: Video Tools (TEST-ORDER has no cluster id). Dedicated FPS tool; a 36-line wrapper around shared `VideoEditTool` + `fpsFilter` (`fps=N` drop/duplicate). Closest siblings: #245 Video Studio (`videoEdits` IDENTICAL), Video Speed Changer (correctly distinguished in the FAQ), Video Converter. `FPS_CHOICES` / `fpsFilter` live in shared `gifOps`.

## P1s
1. Full playable result at remain 0 — item (c) is P1. Change frame rate toasts “Frame rate changed” and shows a full `<video controls>` of the finished MP4 (`holdWhenTrialUsed` does not hold; no `result-locked`). Download is gated by the Day Pass CTA and `usage.log` is not sent on Change. Repeated across listed rates, VFR, short and silent clips, and Firefox. Cite `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. Evidence: `evidence/after-up-24-to-30.jpg`; Chromium/Firefox 30→24 blob 41,362 bytes, sha256 `7fa9a4264d851cb67ecb5a756e8b72104a0f65f6b3c48886af10a5079ade13a4`.
2. Ctrl+P at remain 0 — cross-tool (a), same lists. Print-guard text appears with the correct $1, but Download / Save / New / Share stay visible. `evidence/print-up-24-to-30.jpg`.

Item (b) is already correct here (guard quotes $1 on a Professional page). Keep it tier-aware.

Official Download was not taken: every context, including brand-new Chromium and Firefox device ids, opened at remain 0. 0 uses spent; keep-min held. Daily pools appear IP-keyed.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PARTIAL · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog FAIL (no post; tried slugs 404) · 10 YouTube exists FAIL (no VideoObject, no embed, not in the catalog) · 11 FAQ PASS · 12 Video review N/A (no walkthrough to review) · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL · 16 Usage count PARTIAL · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL (true frame interpolation / RIFE-style demand) · 20 Merge PARTIAL (keep the focused landing page; it already shares VideoEditTool / videoEdits with the edit suite — do not fold it only into #245 unless the Studio FPS control is equally findable) · 21 Useful PASS · 22 Duplicates PARTIAL.

Also: typo set N/A (preset `<select>` only; 23.976 / 29.97 / 1 / 120 cannot be set — P2 vs Details “1 to 120”); Reset leaves fps sticky at 60; 3-frame 30→24 left audio at 0.100 s and video at 0.0833 s; overflow 9/17 px at 320/360; 1 serious axe `aria-hidden-focus`; incomplete locales. Firefox 30→24 bytes identical to Chromium. On normal clips, ffprobe shows exact target CFR, frame count = fps × duration, and video duration = audio duration. Raising fps shows the honest “frames were repeated” note. No motion interpolation (documented).

## Competitors and AI demand
HandBrake, Shutter Encoder, ffmpeg (`fps=` vs `minterpolate`), CapCut, Adobe, VEED, Clideo, and AI interpolators such as Flowframes / RIFE / FILM. This page’s edge is on-device FFmpeg.wasm, an honest “raising fps will not look smoother” note, duration-preserving drop/duplicate, a $1 day pass, and no upload. The real product gap is optional true interpolation (and broadcast rates 23.976 / 29.97). That is the AI/demand item: offer a slower “smooth” mode later, and keep the current `fps=` path as the default so files stay small and predictable.

## CLAUDE MUST
Hold the result player and the “Frame rate changed” toast at remain 0 (item (c) is P1 here); keep Download gated. Shared print (a): hide the action buttons too; (b) already says $1 on this Professional page — keep the guard tier-aware. Either expose custom fps 1–120 (including 23.976 / 29.97) or stop claiming the engine accepts rates the list does not offer. Reset should restore 30 fps. Keep audio duration in lockstep with video on short clips. Tighten 320/360 and fix `aria-hidden-focus`. Add a Professional-priced YouTube walkthrough if the tool stays standalone.

## Package
Zip: `/workspace/deep/zips/FDP-248-change-video-fps-2026-12-06.zip` (sha256 and size in the chat report after pack).
