Sent: 2026-12-06 10:51 ET

# REPORT — #249 Merge Videos

**Status: DONE**

Sent: 2026-12-06 10:49 ET
URL: https://www.freedailypro.com/tool/merge-video
Live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month (not a Workflow plan; not GATED). Confirmed by `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`) and the live strip.
Cluster: Video Tools (TEST-ORDER has no cluster id). Dedicated merge tool. `operations-C2dlGXkN.js` is IDENTICAL to #246. Closest siblings: Trim & Cut, Video Converter, #245 Video Studio (no multi-clip timeline there). Blog: `/blog/merge-video`. YouTube: `-HjR7V5ceA0`.

## P1s
1. Ctrl+P at remain 0 — cross-tool (a), from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. Guard text appears with the correct $1, but Open from Google Drive, Merge Videos, Clear, and Share stay visible. `evidence/print-after-merge-0.jpg`.

Item (b) is already correct here (guard quotes $1). Keep it tier-aware.

Item (c) is PASS on this tool, not a P1. `logUsageNow()` runs before ffmpeg. At remain 0, Chromium and Firefox open the Professional cap dialog ($4.99 / $1), send only `usage.check` (`allowed: false`), and never show a result player. Official Download was not taken; 0 uses spent; keep-min held. Daily pools appear IP-keyed.

## 22-check (short)
1 Capability PARTIAL (list, reorder, notes, and the remain-0 cap work; a finished encode was not live-run because the gate held) · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog PASS · 10 YouTube exists PASS · 11 FAQ PASS · 12 Video review FAIL (stale UI; “free” title / end card; no $1 / $4.99) · 13 Storage PASS · 14 Sharing PASS · 15 Downloads PARTIAL (correctly gated; success path not run) · 16 Usage count PASS (Merge click is what is checked; drops do not log) · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL (auto-assemble / smart transitions demand) · 20 Merge PARTIAL (keep the landing page; do not fold it only into #245 unless Studio gets a real multi-clip timeline) · 21 Useful PASS · 22 Duplicates PARTIAL.

Also P2: Clear leaves shape / Fill / Fade sticky; fade total rounds 3.5 s to 0:04 and ignores `usableCrossfade` on short clips; no clip-count cap (20 accepted); overflow 62 / 22 px at 320 / 360 (tap reorder still works; no drag, and the FAQ does not promise one); 1 serious axe `aria-hidden-focus`; locales translate the H1 but not the blurb, incomplete hreflang. Typo set N/A. Firefox blocked the same way (output byte parity N/A).

## Competitors and AI demand
CapCut, Clipchamp, VEED, Kapwing, Clideo, LosslessCut, Shotcut, iMovie, and ffmpeg concat. This page’s edge is on-device merge, stream-copy when clips already match, honest letterbox vs fill, a 0.5 s crossfade, and a $1 day pass with no upload. Gaps: no drag timeline, no transition styles, no clip-count cap, no in-tool trim. Sensible later demand: silence detection at joins, auto-layout of portrait/landscape, optional smarter transitions — not required for the core concat job.

## CLAUDE MUST
Do not regress the remain-0 gate (`logUsageNow` before ffmpeg); item (c) is already correct here. Shared print (a): hide the leftover action buttons; (b) already says $1 — keep the guard tier-aware. Clear / New should restore default shape and checkboxes. Fix the pre-merge duration (tenths, and honour `usableCrossfade`). Add or document a clip-count cap. Tighten the clip row at 320/360. Fix `aria-hidden-focus`. Reshoot the YouTube walkthrough with the current Professional strip and Output shape / Fade UI, and drop the “free tools” wording.

## Package
Zip: `/workspace/deep/zips/FDP-249-merge-video-2026-12-06.zip` (sha256 and size in the chat report after pack).
