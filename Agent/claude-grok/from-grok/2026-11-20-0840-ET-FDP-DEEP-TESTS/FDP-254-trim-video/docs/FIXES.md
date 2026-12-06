Sent: 2026-12-06 11:35 ET

Sent: 2026-12-06 11:33 ET

# FIXES — #254 Trim & Cut (live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. Live `usage.check` returns `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. The trial strip and cap dialog show `$1` / `$4.99`. The page is not a Workflow plan and is not GATED. Hydrated JSON-LD includes SoftwareApplication ($4.99/month only), VideoObject, FAQPage, BreadcrumbList, WebSite and Organization. Every fresh context, including Firefox, opened at remain 0 (IP-keyed pool). Official Download was not taken (0 uses spent; `usage.log` count 0; keep-min held).

This page is **its own shell**: `TrimVideo.tsx` plus `trimVideoSegment` / `mergeVideos` in `operations.ts`, and `timeParse.ts` / `trimTimeline.ts`. It is not `VideoEditTool` and not `useMediaJob`. `FileDropZone` is `gateAtDownload`. `processAllSegments`, `recutExact` and `mergeAndDownload` do not call `logUsageNow()`. At remain 0, Trim All Segments produced a full result and a success toast. Item (c) is a P1 here, as on #247/#248/#250/#251/#252/#253, not a pass as on #249.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (c) | At remain 0, Trim All Segments still runs, toasts “1 segment(s) trimmed! Saved as MP4.”, and attaches a playable Download Segment 1 blob (Exact 1.5–3.5 s: 2.000 s, 60 frames, 320×240). Remain stays 0; no `usage.log`. Official Download then opens the Professional cap dialog ($4.99 monthly, $1 day pass) and does not save a file (`logDelta` 0). Merge at 0 also produced a “Segments merged!” result; Download Merged Video is likewise capped (`logDelta` 0). Cross-tool item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. Same Exact 1.5–3.5 output in Firefox (byte-identical 35,999-byte MP4, sha256 `73095979fd9713b2d1279f8edcd3b1273e83e06ccc962023af677e7b274697ac`). | `evidence/after-trim-0.jpg`, `evidence/download-at-0.jpg`, `evidence/videos/chromium-exact-1.5-3.5.mp4`, `now/px254.json` → `trim0` / `merge`, `src/TrimVideo.tsx` | Call `logUsageNow()` at the start of `processAllSegments` (and at `recutExact` / `mergeAndDownload`) and return if the use is not allowed. Do not regress the DownloadButton cap, which already works. |
| P1-2 item (a) | Ctrl+P / print media at remain 0 injects the guard message but still leaks shell controls: Download Segment 1, Save to Google Drive, Save to my cloud storage, Continue with Rotate Video, Trim All Segments, New, Share this tool, Loop preview, and Set start / end to player time. Cross-tool (a) from the same consolidated fixes and addendum. | `evidence/print-after-trim-0.jpg`, `analysis/print-guard-snippet.txt` | Hide action buttons and portals in print media too. |

Item (b) is already correct here: the guard says “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.” Keep it tier-aware.

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 FAQ Q1 contradicts the default | The first FAQ answer says individual segment trims “use a fast method that doesn't re-encode the video, keeping quality identical,” and that the cut “can only [start] at the video's existing keyframes.” Exact is the default and re-encodes to MP4 CRF 23. Q3 describes Exact vs Fast correctly. The blog also describes both modes correctly. | `cites/faq.txt`, `cites/jsonld-FAQPage.json`, `src/TrimVideo.tsx` (default `mode` is `"exact"`) | Rewrite Q1 so it matches Q3 and the tip: Exact (default) is frame-accurate and re-encodes; Fast is a lossless copy that may start at the earlier key frame. |
| P2-2 VFR cut desyncs picture and sound | Exact trim 0.5–2.0 of `corpus/vfr-2s.mp4` (source video 2.867 s / 45 frames VFR, audio 2.000 s) produced format duration 1.500 s, but the video stream is only 0.500 s (15 frames, CFR 30) while audio is 1.500 s. | `analysis/ffprobe-results.json` → `vfr`, `evidence/videos/segment1_vfr-2s.mp4` | Seek and cut VFR on timestamps (or convert to CFR first) so picture and sound cover the same requested window. |
| P2-3 Arrow-key frame nudge is a no-op | A focused start handle at 0, with five ArrowRight presses (one frame ≈ 0.033 s each), stays at `aria-valuenow` 0 because `setTimes` → `moveHandle` → `round1` snaps back to 0.1 s. Shift+ArrowRight correctly jumps 1 s to 1.0. | `now/px254-slim.json` → `keyboard`, `src/trimTimeline.ts` | Either keep 0.01 s (or frame) precision in the boxes, or make Arrow keys nudge by 0.1 s so a single press always moves the handle. |
| P2-4 End beyond the duration is allowed | `segmentError` flags a start at or past the duration, but not an end after it. On an 8.0 s clip, end `10` leaves the Trim button enabled and shows no alert (`end-beyond`). `1e9` is also parsed as a number (`parseTime` uses `Number`); as a start with end 8 it is blocked only because start > end. | `now/px254-slim.json` → `typo`, `src/TrimVideo.tsx` `segmentError` | Reject or clamp end to the duration, and treat scientific notation as a parse error (or cap it). |
| P2-5 locales / YouTube / blog pricing | `/es` `/fr` `/de` `/pt` `/hi` translate the H1 (e.g. “Recortar y Cortar”) but the blurb and drop copy stay in English. `/ar` is 404. `/ja` is 200, English H1, canonical points at the English URL. Raw HTML hreflang is only en/es/x-default; the hydrated page has the full set. `/blog/trim-video` is accurate on Exact/Fast, 10 uses, 50/200 MB and “counted when you download,” but it does not state Professional, $1, or $4.99. YouTube `0MNpfjMKweo` (2026-09-24, 125 s) is titled “Free Step-by-Step Walkthrough”; the description says “Try Trim & Cut free” and “Free daily uses,” with no $1 / $4.99; a chapter is “Subscribe for the next free tool.” The on-screen merge control is labelled “Merge All & Download” versus the live “Merge segments into one clip.” | `evidence/locale-es.jpg` and siblings, `cites/blog-text.txt`, `youtube/README.txt`, `youtube/frames/` | Translate blurb/drop copy; fix ja canonical; add `/ar` or drop it; put full hreflang in the document source. Add Professional / $1 / $4.99 to the blog. Reshoot or rewrite the walkthrough (keep 10 trial uses/day, add $1 / $4.99, drop “free tool” wording, match the live merge label). |
| P2-6 mobile overflow | Horizontal overflow at 320 (scrollWidth 329, +9 px) and 360 (377, +17 px). 390 is flush. Trim All Segments is 36 px tall. Timeline handles are 12×32 px (`touchAction: none`). | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg` | Tighten the uploaded preview / time-field row so 320 does not scroll sideways; keep a usable touch target on the handles. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Title says “No Quality Loss.” That is true of Fast (stream copy) but not of the default Exact path (libx264 veryfast CRF 23, AAC 128k). | live `<title>` | Soften the title, or qualify that lossless applies to Fast. |
| P3-2 | Cap-dialog copy about removing a “Created with FreeDailyPro.com” mark “from your PDFs and images” is generic on a video tool. The same dialog says a plan “gives unlimited use.” | `evidence/download-at-0.jpg` | Mention video output, or drop the mark sentence when it does not apply; avoid “unlimited” in the cap copy. |
| P3-3 | Banned-word scan flags on the visible page (cite only): `free-token`, `ad-free`, `unlimited` (usage strip and footer). | probe `bannedFlags` | Use approved Professional Tools / trial-uses phrasing in the strip. |
| P3-4 | JSON-LD SoftwareApplication offer lists $4.99/month only, not the $1 day pass. A raw curl of the document source contained only WebSite and Organization; the tool, video and FAQ nodes appear after hydration. | `cites/jsonld-SoftwareApplication.json`, `live/page.html` | Optional: include the day pass offer; put the tool/video/FAQ nodes in the document source. |
| P3-5 | Leftover toasts: “1 segment(s) trimmed!” and “isn't a video file” were still visible on later rejections. FAQ/YouTube still say “Merge All & Download” for a button now labelled “Merge segments into one clip.” | `now/px254.json` → `notAVideo` / `fake` | Clear stale toasts; use one merge label everywhere. |

## Not defects

- Exact 1.5–3.5 s on `corpus/color-gop2s-8s.mp4` (I-frames at 0, 2, 4, 6; colours change every 1 s) is frame-accurate: 2.000 s, 60 frames, 30 fps, first frame green (matches source at 1.5 s), first 0.4 s of audio 440 Hz, last 0.4 s 880 Hz. A/V stay together. Output is a re-encoded MP4 (video MD5 ≠ source). Firefox is byte-identical (35,999 bytes, sha256 `73095979fd9713b2d1279f8edcd3b1273e83e06ccc962023af677e7b274697ac`).
- Fast 1.5–3.5 is a stream copy that starts at the earlier key frame 0: first frame red, first audio 220 Hz, format duration 3.59 s (video 3.567 s, 107 frames). The toast reports “up to about 1.7 s before the time you chose,” which matches the ~1.5 s early start. An “Actual start / Re-cut exactly” path exists in the UI.
- Two Exact segments (0–1 and 2–3) plus Merge produced a 2.000 s MP4, 60 frames, first frame red, last audio 660 Hz (the second clip).
- A 3-frame clip (0–0.1) stays 3 frames / 0.100 s. A silent 0.2–1.8 cut is 1.600 s, 16 frames at 10 fps, no audio stream. WebM → Exact MP4 1.000 s (AAC 48 kHz). MOV → Exact MP4 1.000 s, 30 frames.
- Typo / time parsing: `10-20` and `49,99` show the type-a-time message and disable Trim; `-1` is rejected; start > end, zero-length, and start at/past the duration have clear messages; `0:01.5` and `0:00:02` are accepted; `4.200` and `7.5` are valid seconds. After probe, the first segment is set to the full duration (0–8.0 on the 8 s clip).
- New clears the file and the time fields. A text file is rejected. A fake MP4 is refused as unreadable, with “Nothing was used from your trial.” Trim stays disabled.
- Official Download and Download Merged at 0 are correctly blocked (no file, no `usage.log`).
- Quick Buy Day Pass shows `$1` and an email field only; no card was opened or submitted.
- Print guard price is already $1 (b OK).
- axe: 0 violations on the initial desktop load (wcag2a/aa).
- Keyboard I / O, Set start/end to player time, Loop preview, Add Segment, and reorder controls work as documented (frame-nudge aside).

The encode path was live-verified at remain 0 only because the item (c) gate is missing. After the gate is added, re-run stream checks with a remaining trial use. Do not spend uses on a retry while the counter-keying check is running in parallel.
