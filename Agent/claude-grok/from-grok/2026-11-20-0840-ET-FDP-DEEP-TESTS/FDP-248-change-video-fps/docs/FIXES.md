Sent: 2026-12-06 10:44 ET

Sent: 2026-12-06 10:43 ET

# FIXES — #248 Change Video Frame Rate (live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. Live `usage.check` returns `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. The trial strip and Quick Buy copy show `$1` / `$4.99`. The page is not a Workflow plan and is not GATED. JSON-LD SoftwareApplication lists $4.99/month only (no $1 day pass). Every fresh context, including Firefox, opened at remain 0 (IP-keyed pool, same as #245–#247). No official Download was taken (0 uses spent; keep-min held). `usage.log` never fired on Change frame rate; the gate is on Download.

The engine is ffmpeg `fps=N` (drop/duplicate). There is no motion-blend / `minterpolate` path. The FAQ and the post-run note say this honestly.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (c) | At remain 0, Change frame rate still runs, toasts “Frame rate changed”, and shows a full playable result (`<video controls>`, 320×240, 2.00 s on the standard clips) plus the raise-rate note when frames are repeated. `ResultPreview` is not held (`data-testid="result-locked"` absent). Teal Download video is visible next to “0 remaining today Get a Day Pass to download”. Repeated on 24→30, 30→24/25/12/48/50/60, 60→30, 10→30, VFR→30, a 3-frame clip, a silent clip, and Firefox. Cite item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. | `evidence/after-up-24-to-30.jpg`, `evidence/videos/up-24-to-30.mp4` (42,935 bytes), `evidence/videos/down-30-to-24.mp4` (41,362 bytes, sha256 `7fa9a4264d851cb67ecb5a756e8b72104a0f65f6b3c48886af10a5079ade13a4`, identical in Firefox), `now/px248.json` | Honor `holdWhenTrialUsed` on `ResultPreview`. Do not toast success or show a playable result when `allowed` is false. Keep Download gated. |
| P1-2 item (a) | Ctrl+P / print media at remain 0 leaks action buttons (Download video, Save to Google Drive, Save to my cloud storage, New, Share this tool) even though the print-guard `::before` message is injected and the video is `visibility: hidden`. Cross-tool (a), same lists as above. | `evidence/print-up-24-to-30.jpg`, `analysis/print-guard-snippet.txt` | Hide action buttons and portals in print media too. |

Item (b) is not a typo on this page: the guard already says “Get a $1 day pass…”, which matches Professional. Keep it tier-aware. Still a cross-tool item; already correct here.

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 typo / custom fps | There is no `input[type=number]`, so the strict typo set (`4.200`, `1e9`, `10-20`, `49,99`, `-1`, `7.5`) is N/A as a typed field. FPS is a `<select>` of 12, 15, 24, 25, 30, 48, 50, 60 (default 30). Typing `4.200` into the closed select jumps to 48 via native typeahead; other typo strings leave 30. Values the brief asked for — 23.976, 29.97, 1, 120, 0, negatives, arbitrary decimals — cannot be chosen. Details copy says “Rates from 1 to 120 are accepted by the engine; the list offers the common ones,” and `fpsFilter` indeed allows 1–120, but the UI never exposes that. | `src/ChangeVideoFps.tsx`, `src/gifOps.ts` (`FPS_CHOICES`, `fpsFilter`), `now/px248.json` → `typo`, `official/sections.txt` | Either add a custom field (1–120, including 23.976 / 29.97) with real validation, or stop telling people the engine accepts rates the list does not offer. Keep 0 / negatives out of reach (already true). |
| P2-2 Reset sticky fps | Reset clears the file and returns the drop zone, but the parent `useState(30)` is not reset. Re-uploading after selecting 60 still shows 60. | `now/px248.json` → `reset.sticky: "60"`, `evidence/after-reset-reupload.jpg` | Reset (and New) should restore the default 30 fps. |
| P2-3 short-clip A/V length | A 3-frame 30 fps source (0.100 s video and audio) converted to 24 fps produced 2 video frames (0.0833 s) with stream-copied audio still 0.100 s. Longer clips kept video duration = audio duration exactly. | `analysis/ffprobe-outputs.json` (`short-3frames-to-30.mp4`) | Pad/trim the audio to the video duration after `fps=`, or pick a frame count that preserves the source duration. |
| P2-4 mobile overflow | Horizontal overflow at 320 (scrollWidth 329) and 360 (377). 390 is flush. | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg` | Tighten the usage strip / action row on narrow viewports. |
| P2-5 locales | `/es` translates chrome and the trial line (`Prueba: 10 usos/día`, `$1` / `$4.99`) but leaves the H1, title, and blurb in English. `/fr` `/de` `/pt` `/hi` return 200 with mixed chrome, English title/H1, prices as `1 $` / `4,99 $`, and canonical pointing at the English URL. hreflang is only `en`, `es`, `x-default`. `/ar` is 404. | `evidence/locale-es.jpg`, live locale fetches | Add hreflang + self-canonical for every published locale; translate title, H1, and tool copy. |
| P2-6 axe | Initial desktop load: 1 serious `aria-hidden-focus` (wcag2a/aa). | `now/px248.json` → `axe` | Stop leaving a focusable node inside `aria-hidden` (often the cookie or a closed dialog). |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Marketing blurb / title say “24, 25, 30, 50 or 60” (title: “24, 30 or 60”) but the list also has 12, 15 and 48. | live H1 blurb, `<title>`, `official/sections.txt` | List the actual choices, or say “common frame rates including 24, 25, 30, 50 and 60.” |
| P3-2 | “Frame rate changed” toasts can stack, and a success toast can linger onto the next reject (not-a-video). | `now/px248.json` | Dismiss the previous toast; do not toast at remain 0 (see P1-1). |
| P3-3 | No YouTube walkthrough (no VideoObject, no embed, not in `ToolVideoEmbed`). No blog post (tried slugs 404). “More from Video Tools” omits Video Speed Changer (named in the FAQ) and Video Converter is present but Video Studio is not. | `youtube/README.txt`, live related links | Add a Professional-priced walkthrough, a short editorial post, and the Speed Changer sibling link. |
| P3-4 | Banned-word scan flags on the visible page (cite only): `free-token`, `ad-free`, `unlimited`. They sit in the usage strip and footer, not the H1. | `now/px248.json` `bannedFlags` | Use approved Professional Tools / trial-uses phrasing in the strip. |
| P3-5 | No on-page readout of the source frame rate until after a raise (the repeat note). | `evidence/desktop-uploaded.jpg` | Show “This video is X fps” next to the select before Change. |

## Not defects

- Drop/duplicate via `fps=` matches the FAQ: raising 24→30 / 30→60 / 30→48 / 30→50 / 10→30 shows the “frames were repeated… Motion will not look smoother” note; lowering does not.
- On standard clips, output is CFR at the exact target (`avg_frame_rate` = `r_frame_rate` = N/1), frame count = N × duration, video duration = audio duration, audio stream-copied when AAC. H.264 yuv420p, +faststart. Silent sources get `-an`.
- VFR input (`avg` 24, gaps in PTS) was converted to 30 fps CFR, 60 frames, 2.000 s.
- 12 / 15 / 24 / 25 / 30 / 48 / 50 / 60 all succeeded from the list.
- A non-video text file is rejected with a toast. A fake `.mp4` is accepted then stopped with “No picture was found in this file. Is it really a video?”
- Firefox 30→24 is byte-identical to Chromium (41,362 bytes, sha256 `7fa9a4264d851cb67ecb5a756e8b72104a0f65f6b3c48886af10a5079ade13a4`).
- Quick Buy Day Pass shows `$1` and an email field only; no card was opened or submitted.
- Interpolation / 23.976 is absent by design in the current `fps=` path; that is a completeness gap (P2-1), not a broken promise — the FAQ is honest.
