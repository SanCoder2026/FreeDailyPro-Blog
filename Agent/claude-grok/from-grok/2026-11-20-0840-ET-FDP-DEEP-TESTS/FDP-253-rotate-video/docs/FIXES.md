Sent: 2026-12-06 11:26 ET

Sent: 2026-12-06 11:24 ET

# FIXES — #253 Rotate Video (live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. Live `usage.check` returns `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. The trial strip and cap dialog show `$1` / `$4.99`. The page is not a Workflow plan and is not GATED. Hydrated JSON-LD includes SoftwareApplication ($4.99/month only, no $1 day pass), VideoObject, FAQPage, BreadcrumbList, WebSite and Organization. Every fresh context, including Firefox, opened at remain 0 (IP-keyed pool). Official Download was not taken (0 uses spent; `usage.log` count 0; keep-min held).

This page uses the `VideoEditTool` shell (`VideoEditTool-NuQ8IGvr.js`), IDENTICAL to #248 / #250 / #252, plus `planRotate` in `videoEdits-CWDYt8il.js` (also IDENTICAL). Unique wrapper: `RotateVideo-BW7wXD9-.js`. `VideoEditTool.run()` does not call `logUsageNow()`. `FileDropZone` is `gateAtDownload`. At remain 0, Apply produced a full playable result. Item (c) is a P1 here, as on #247/#248/#250/#251/#252, not a pass as on #249.

A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`. The second copy in the #252 zip was not intentional.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (c) | At remain 0, Apply still runs, toasts “Video rotated”, and shows a playable result `<video>` (CW lossless: browser displays 240×320, 2.000 s, controls, not locked, audio present). Remain stays 0; no `usage.log`. Official Download then opens the Professional cap dialog ($4.99 monthly, $1 day pass) and does not save a file (`logDelta` 0). Cross-tool item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. `ResultPreview` defaults `holdWhenTrialUsed` to true, but the video branch never honours it. Same in Firefox (byte-identical 21,774-byte MP4, sha256 `d54feb11eac794df52cab5985327ca65fd13419ec2f0e801fb65ee7a69197dbd`). | `evidence/after-rotate-0.jpg`, `evidence/download-at-0.jpg`, `evidence/videos/chromium-cw-lossless.mp4`, `now/px253.json` → `rotate0`, `src/VideoEditTool.tsx`, `src/RotateVideo.tsx` | Gate the encode: call `logUsageNow()` at the start of `VideoEditTool.run()` (this also covers #248 / #250 / #252 and later speed / trim tools that share the shell) and return if it is not allowed. Honour `holdWhenTrialUsed` for video previews. Do not regress the Download gate, which already works. |
| P1-2 item (a) | Ctrl+P / print media at remain 0 injects the guard message but still leaks shell controls: Download video, Save to Google Drive, Save to my cloud storage, Continue with Compress Video, New, Share this tool. Cross-tool (a) from the same consolidated fixes and addendum. The result `<video>` itself was hidden. | `evidence/print-after-rotate-0.jpg`, `analysis/print-guard-snippet.txt` | Hide action buttons and portals in print media too. |

Item (b) is already correct here: the guard says “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.” Keep it tier-aware.

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 FAQ stale vs lossless path | The first FAQ answer says rotating “has to be re-encoded, so it is not bit-identical.” That is false for the default 90/180 path on MP4/MOV H.264 or HEVC, which only writes a rotation flag and leaves the picture and sound bit-identical (video and audio MD5 match the source). The blog and the in-page result note describe the fast/slow split correctly. | `cites/faq.txt`, `cites/jsonld-FAQPage.json`, `evidence/after-rotate-0.jpg`, `analysis/ffprobe-results.json` | Rewrite the quality FAQ to match `planRotate` and the blog: flag copy for ordinary 90/180 turns; re-encode for mirror, flip, forced re-encode, other formats, or a clip that already has a flag. |
| P2-2 odd-dimension forced re-encode fails | A 321×241 yuv444p MP4 takes the lossless flag path (coded size kept, display matrix −90, player 241×321). Ticking “Re-encode the picture” and clicking Apply fails with a generic “codec this tool doesn't support / phone-recorded .mov” toast. No result. `transpose` + `libx264` `yuv420p` cannot use odd sides. | `now/px253.json` → `oddReencode`, `evidence/after-odd-reencode.jpg`, `corpus/odd-321x241-2s.mp4` | Pad or crop to even, convert to yuv420p, and say so; or show a short “odd size, will be saved as N×M” message. Do not use the generic phone-codec error. |
| P2-3 locales | `/es` `/fr` `/de` `/pt` `/hi` are 200 with self-canonicals. The H1 stays “Rotate Video”; the blurb and drop copy stay in English. `/ar` is 404. `/ja` is 200 but its canonical points at the English URL (same pattern as siblings for zh/ko/id). The hydrated page has a full hreflang set; the raw document source only lists en, es, and x-default. Trial-strip prices are present (fr/de use `1 $` / `4,99 $`). | `evidence/locale-es.jpg` and siblings | Translate the H1, blurb, and drop copy; give ja/zh/ko/id a self-canonical; add `/ar` or drop it from any future hreflang; put the full hreflang set in the document source. |
| P2-4 YouTube wording and stale About | Walkthrough `3XvQdeZuFR0` exists (upload 2026-10-16, 62 s). Description says “10 trial usages every day” and omits $1 / $4.99. On-screen strip shows $1 and $4.99 but uses the banned ad-free / unlimited phrasing. The on-screen About still says the video “is re-encoded to MP4, so it takes longer than a simple copy,” and the re-encode checkbox is not shown. The live About text already describes the lossless flag. | `youtube/README.txt`, `youtube/frames/f-02.jpg`–`f-04.jpg`, `youtube/meta-slim.json` | Reshoot or patch the About and controls to the current five buttons plus the re-encode checkbox; keep $1 / $4.99; drop the banned phrasing; mention the flag path. |
| P2-5 mobile overflow / axe | Horizontal overflow at 320 (scrollWidth 329, +9 px) and 360 (377, +17 px). 390 is flush. Apply / Reset are 36 px tall. axe on the initial desktop load: 2 serious (`aria-hidden-focus` on `aside`, `color-contrast` on `.text-muted-foreground/50`). | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg`, `now/px253.json` → `axe` | Tighten the uploaded-file / mode-chip row; enlarge primary actions a little on narrow viewports; fix the two axe hits. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Document title is `Rotate Video Online - Turn or Flip a Video 90 or 180 Degrees` with no “\| FreeDailyPro” suffix (unlike most sibling video tools). | live `<title>` | Add the site name. |
| P3-2 | Cap-dialog copy about removing a “Created with FreeDailyPro.com” mark “from your PDFs and images” is generic on a video tool. The same dialog says a plan “gives unlimited use.” | `evidence/download-at-0.jpg` | Mention video output, or drop the mark sentence when it does not apply; avoid “unlimited” in the cap copy. |
| P3-3 | Banned-word scan flags on the visible page (cite only): `free-token`, `ad-free`, `unlimited` (usage strip and footer). | probe `bannedFlags` | Use approved Professional Tools / trial-uses phrasing in the strip. |
| P3-4 | JSON-LD SoftwareApplication offer lists $4.99/month only, not the $1 day pass. A raw curl of the document source contained only WebSite and Organization; the tool, video and FAQ nodes appear after hydration. | `cites/jsonld-SoftwareApplication.json`, `live/page.html` | Optional: include the day pass offer; put the tool/video/FAQ nodes in the document source. |
| P3-5 | Leftover toasts: “Video rotated” was still visible after a later not-a-video rejection; the not-a-video toast was still visible on the fake-file error; the odd-reencode error toast was still visible after a successful WebM run (the WebM result itself was fine). | `now/px253.json` → `notAVideo`, `fake`, `webm` | Clear stale toasts when a new file is chosen or a new run finishes. |

## Not defects

- Rotate quality matches `planRotate`, the blog, and the result notes:
  - Default 90/180 on MP4/MOV H.264 is lossless: coded 320×240 unchanged, video and audio MD5 identical to the source, Display Matrix `rotation` −90 (CW), +90 (CCW), −180 (180). Raw (no autorotate) corners stay TL red, TR green, BL blue, BR yellow. Autorotate / the in-page player shows the correct turned corners (CW: TL blue, TR red, BL yellow, BR green). Browser `videoWidth`/`videoHeight` swap on 90° (240×320). Result note: “Turned without re-encoding: the picture is untouched and the file now carries a rotation flag…”
  - Forced re-encode of CW bakes the pixels (coded 240×320, no matrix); corners match 90° CW in both raw and auto; AAC is still copied (audio MD5 unchanged).
  - Mirror left-right and flip top-bottom re-encode in place (320×240, no matrix); corners match hflip / vflip.
  - A second CW on a file that already has a flag re-encodes and compounds correctly (180° corners, no leftover matrix). Result note: “This clip already carries a rotation flag, so it was re-encoded to turn it reliably.”
  - WebM (vp9+opus) is re-encoded to MP4 240×320 h264+aac; MOV is lossless with the same matrix as MP4; a silent clip stays silent (no audio stream, video MD5 unchanged, matrix −90); duration and fps are preserved (2.000 s, 30 fps, 60 frames on the corner clip; silent 10 fps / 20 frames kept).
- Firefox CW lossless and flipH outputs are each byte-identical to Chromium (21,774 and 21,748 bytes).
- Typo set is N/A (mode buttons + re-encode checkbox only; no numeric field).
- Reset clears the file, the mode row, and the re-encode checkbox.
- A text file is rejected (“isn't a video file”). A fake MP4 is refused (“No picture was found in this file. Is it really a video?”). No result, no Download.
- Official Download at 0 is correctly blocked (no file, no `usage.log`).
- Quick Buy Day Pass shows `$1` and an email field only; no card was opened or submitted.
- Print guard price is already $1 (b OK).
- `/blog/rotate-or-flip-phone-video-the-right-way` (200; `/blog/rotate-video` is 404) is accurate: Professional, 10 trial uses, $1, $4.99, 50/200 MB, five actions, lossless flag vs re-encode, existing-flag case, Merge is not claimed here.

The encode path was live-verified at remain 0 only because the item (c) gate is missing. After the gate is added, re-run stream checks with a remaining trial use. Do not spend uses on a retry while the counter-keying check is running in parallel.
