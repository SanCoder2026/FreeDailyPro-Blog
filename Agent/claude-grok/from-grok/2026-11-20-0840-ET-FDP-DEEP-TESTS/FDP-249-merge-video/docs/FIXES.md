Sent: 2026-12-06 10:51 ET

Sent: 2026-12-06 10:49 ET

# FIXES — #249 Merge Videos (live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. Live `usage.check` returns `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. The trial strip and cap dialog show `$1` / `$4.99`. The page is not a Workflow plan and is not GATED. JSON-LD SoftwareApplication lists $4.99/month only (no $1 day pass). Every fresh context, including Firefox, opened at remain 0 (IP-keyed pool, same as #245–#248). No official Download was taken (0 uses spent; keep-min held).

Unlike #247 and #248, this tool calls `logUsageNow()` before ffmpeg and returns if `allowed` is false. At remain 0, Merge Videos opens the cap dialog, sends `usage.check` (not `usage.log`), and does not show a result player. Item (c) is therefore not a defect here.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (a) | Ctrl+P / print media at remain 0 still leaks shell controls (Open from Google Drive, Merge Videos, Clear, Share this tool) even though the print-guard `::before` message is injected and there is no result video. Cross-tool (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. | `evidence/print-after-merge-0.jpg`, `analysis/print-guard-snippet.txt` | Hide action buttons and portals in print media too. |

Item (b) is already correct here: the guard says “Get a $1 day pass…”. Keep it tier-aware.

Item (c) PASS: no playable result at remain 0. Chromium and Firefox both got the Professional cap dialog (`$4.99` monthly, `$1` day pass) and no `<video>` of a merge. See `evidence/after-merge-0.jpg` (no player) and `now/px249.json` → `firefox.dialog`.

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 Clear sticky options | Clear (and New) empty the clip list but leave Output shape, Fill the frame, and Fade between clips at their last values. After a square + fill + fade session, a fresh pair of landscape clips still opened on leftover settings, and the mismatch note described 1080×1080 / crop. | `now/px249.json` → `clear`, later `runs[].before.mismatch` | Reset shape to `first` and both checkboxes to off when the list is cleared. |
| P2-2 Fade total vs engine | The “Total length about …” line subtracts a full 0.5 s per join whenever Fade is ticked, and `fmtTime` uses `Math.round` on the seconds (3.5 s → `0:04`, same as the hard-cut total). `usableCrossfade` in `mergePlan.ts` shrinks or disables the fade when a clip is very short (0 below 0.1 s). Twenty 1-frame clips with Fade still on showed “Total length about 0:00 (0.5 s overlap at each join)”, which would not match a no-fade engine run. | `now/px249.json` → `fadeTotal`, `maxCount.totalLine`, `src/MergeVideo.tsx`, `src/mergePlan.ts` | Use `usableCrossfade` for the pre-merge total, and format tenths (0:03.5) instead of rounding to the same whole second. |
| P2-3 No clip-count cap | There is no documented or enforced maximum. Twenty uniquely named 1-frame clips were accepted with no warning. Memory/size is the only backstop (`checkFileSize` on the combined set). | `evidence/max-20-clips.jpg`, `src/MergeVideo.tsx` `handleFiles` | Pick and show a safe cap (and a message), or state clearly that only total size is limited. |
| P2-4 mobile overflow | Horizontal overflow at 320 (scrollWidth 382) and 360 (382). 390 is essentially flush (391). Arrow/remove controls are 44×44 and reorder-by-tap works; the clip row still juts past the viewport. No drag-and-drop reorder is offered (arrows only; FAQ agrees). Drag is N/A. | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg` | Stack the filename and the icon buttons, or allow the name to wrap/truncate, so 320 does not scroll sideways. |
| P2-5 locales | `/es` `/fr` `/de` `/pt` `/hi` translate the H1 (`Fusionar Videos`, `Fusionner des Vidéos`, …) and the trial line, but leave the tool blurb in English. hreflang is only `en`, `es`, `x-default`. `/fr` `/de` `/pt` `/hi` canonical points at the English URL. `/ar` is 404. | `evidence/locale-es.jpg` and siblings | Add hreflang + self-canonical for every published locale; translate the blurb. |
| P2-6 axe | Initial desktop load: 1 serious `aria-hidden-focus` on `aside`. | `now/px249.json` → `axe` | Stop leaving a focusable node inside `aria-hidden` (cookie/aside). |
| P2-7 YouTube walkthrough | The attached video (`-HjR7V5ceA0`, 2026-09-24) is stale and mis-priced in wording: title “Free Step-by-Step Walkthrough”; description “Try Merge Videos free” / “Free daily uses”; end card “200+ Free Productivity Tools.” On-screen UI is older (gold “Pro” badge, “What is this tool?”, no Output shape / Fill / Fade, no current $1 / $4.99 strip). | `youtube/README.txt`, `youtube/frames/`, `youtube/meta-slim.json` | Reshoot with the current Professional strip and options; drop the banned “free tools” phrasing. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Clip size shows `0.0 MB` for files under 0.1 MB. | `evidence/two-clips.jpg` | Show KB below 1 MB. |
| P3-2 typo set | N/A: no numeric text field (Output shape is a select; Fade/Fill are checkboxes). 23.976-style values are not requested here. | `now/px249.json` → `typo` | — |
| P3-3 | Cap-dialog copy about removing a “Created with FreeDailyPro.com” mark “from your PDFs and images” is generic on a video tool. | Firefox / run cap dialogs in `now/px249.json` | Mention video output, or drop the mark sentence when it does not apply. |
| P3-4 | Banned-word scan flags on the visible page (cite only): `free-token`, `ad-free`, `unlimited` (usage strip and footer). | probe `bannedFlags` | Use approved Professional Tools / trial-uses phrasing in the strip. |
| P3-5 | Blog `/blog/merge-video` correctly says adding/ordering is free of charge and the merge click counts against 10 trial usages a day, but never states $1 / $4.99. | `cites/blog-text.txt` | Optional: one line of current Professional pricing. |

## Not defects

- Remain-0 Merge is correctly blocked (`logUsageNow` / `usage.check` `allowed: false`). No result player, no `usage.log`, remain stays 0. Same in Firefox. Item (c) PASS.
- Reorder with up/down arrows works, including tap on a 320-wide phone viewport. Remove works. Adding the same file again toasts “That file is already in the list — skipped the duplicate.”
- Two- and three-clip lists work. A 20-clip list was accepted (see P2-3).
- Pre-merge mismatch notes are accurate for first / landscape / portrait / square and for Fill (crop vs bars). MP4, WebM and MOV files appear in the list. A text file is rejected. A silent clip plus a voiced clip can be queued (engine would fill silence via `anullsrc`; not live-encoded at remain 0).
- Fade checkbox adds the “0.5 s overlap at each join” qualifier (the rounded clock is P2-2).
- FAQ matches the shipped behaviour (arrows, not drag; 0.5 s fade; letterbox vs fill; never stretched).
- Quick Buy Day Pass shows `$1` and an email field only; no card was opened or submitted.
- Print guard price is already $1 (b OK).

Live encode / ffprobe of a finished `merged.mp4` (duration = sum, A/V sync at joins, stream-copy vs re-encode, Firefox byte parity of an output) could not be run: the trial gate held, which is the correct cap behaviour. Those checks remain source-reviewed (`mergePlan.ts`, `operations.ts`) and should be re-run when a trial use is available.
