Sent: 2026-12-06 10:38 ET

Sent: 2026-12-06 10:35 ET

# FIXES — #247 Add Audio to Video (live tier: Professional, 10 trial uses/day, $1 day pass, $4.99/month)

One row per defect. Evidence paths are relative to this folder. Live `usage.check` returns `tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`. The trial strip and Quick Buy copy show `$1` / `$4.99`. The page is not a Workflow plan and is not GATED. JSON-LD SoftwareApplication lists $4.99/month only (no $1 day pass). Every fresh context, including Firefox, opened at remain 0, consistent with the IP-keyed pool observation from #245 and #246. No official Download was taken (0 uses spent; keep-min held). `usage.log` never fired on Make video; the gate is on Download.

## P1

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P1-1 item (c) | At remain 0, Make video still runs, toasts “Sound added”, and shows a full playable 2-second result (`<video controls>`, 320×240, note under the player). `ResultPreview` is not held (`data-testid="result-locked"` absent). The teal Download video button is visible; clicking it opens the Day Pass dialog rather than saving a file. This is a full playable result at 0, so item (c) is P1 on this tool (it was P2 on #246, where only a download control appeared). Repeated on default mix, replace, loop/trim, silent video, MP3/WAV/AAC/OGG, and Firefox. Cite item (c) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`. | `evidence/after-make-0-default.jpg`, `evidence/after-replace-remain0.jpg`, `evidence/videos/replace-remain0.mp4` (51,645 bytes, sha256 `cec30fcfd3f4e51e76339e90ccfe726694d40bfc933f8802c38388f87b0859c5`), `evidence/firefox-replace.jpg`, `now/px247-gaps.json` | Honor `holdWhenTrialUsed` on `ResultPreview`. Do not toast success or show a playable result when `allowed` is false. Keep Download gated (already is). |
| P1-2 item (a) | Ctrl+P / print media at remain 0 still leaks action buttons (Download video, Save to Google Drive, Save to my cloud storage, New, Share this tool) even though the print-guard `::before` message is injected. The processed video itself is hidden. Cross-tool (a), same consolidated list and addendum as above. | `evidence/print-at-0.jpg`, `analysis/print-guard-snippet.txt` | Extend the print guard so action buttons and portals are hidden too, not only `body *` (some controls remain visible). |

Item (b) is not a typo on this page: the print-guard string already says “Get a $1 day pass…”, which matches Professional. Keep the guard tier-aware ($1 here, $3 on Premium). Still a cross-tool item; already correct here.

## P2

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P2-1 typo set | Number fields (Fade in/out, Use sound from, to, Start in video at) mishandle the strict typo set. After a clean type-in: `4.200` stays `4.200` and is HTML-invalid (step 0.5; “nearest valid values are 4 and 4.5”); `1e9` becomes `09`; `10-20` becomes `020`; `49,99` becomes `4999` (invalid on fade because max=30; accepted on delay, which has no max, then fails on Make with “The sound must start before the video ends.”). `-1` correctly becomes `0`. `7.5` is accepted. Volume typo N/A (range sliders). `1e9` / `4999` on delay correctly error when Make is pressed if the stored value is out of range. | `now/px247-gaps.json` → `typo` | Parse with a single numeric policy: reject or clamp scientific notation, strip/reject thousands separators and ranges, clamp to min/max, and either honor `step` or accept tenths such as 4.2. Surface the `checkAudioOptions` errors next to the field, not only after Make. |
| P2-2 silent-video UI | `AddAudioToVideo.tsx` passes `videoHasAudio={null}` and `useVideoMeta` does not expose `hasAudio`. For a video with no audio track, the pre-run NoticeBox “This video has no sound of its own…” never appears, and Mix/Replace plus “Original sound volume” stay on screen. After Make, the result note is correct: “This video has no sound of its own, so the new sound was added to it.” | `src/AddAudioToVideo.tsx`, `src/media.ts`, `src/AudioPanel.tsx`, `evidence/before-silent-video-mix.jpg`, `evidence/after-silent-video-mix.jpg` | Probe or measure whether the file has an audio track and pass a real boolean into `AudioPanel`. |
| P2-3 short-sound copy | When the new file is shorter than the video, the panel says the rest will be silent and suggests Repeat. That is true for Replace (or a silent source). In Mix, the original track continues; `short-noloop.mp4` has no trailing silence. | `evidence/before-short-noloop.jpg`, `analysis/ffprobe-outputs.json` | Make the notice mode-aware: silent remainder only for Replace / no original audio; in Mix, say the new sound ends early and the original continues. |
| P2-4 mobile overflow | Horizontal overflow at 320 (scrollWidth 329) and 360 (377). 390 is flush (390). | `evidence/mobile-320.jpg`, `evidence/mobile-360.jpg`, `now/px247-gaps.json` → `mobile` | Tighten the 5-column fade/trim/delay grid and usage strip on narrow viewports. |
| P2-5 locales | `/es` translates chrome and the trial line (`Prueba: 10 usos/día`, `$1` / `$4.99`) but leaves the H1 and tool blurb in English. `/fr` `/de` `/pt` `/hi` return 200 with mixed chrome, English H1/title, and prices written as `1 $` / `4,99 $`. hreflang is only `en`, `es`, `x-default`. `/fr` `/de` `/pt` `/hi` canonical points at the English URL. `/ar` is 404. | `evidence/locale-es.jpg`, `live/page-fr.html` | Add hreflang + self-canonical for every published locale; translate the title, H1, and tool copy; drop or finish the shell locales. |

## P3

| ID | Issue | Evidence | Fix |
|---|---|---|---|
| P3-1 | Audio file size shows `0.0 MB` for a 25 KB M4A. | `evidence/desktop-uploaded-default.jpg` | Show KB below 1 MB. |
| P3-2 | Details text says “very large videos need a smaller or Pro-sized file.” Vague, and “Pro-sized” is not “Professional Tools” wording. | `official/sections.txt` | Spell out the guest / Professional Tools size policy in plain language. |
| P3-3 | A fake `.mp4` is accepted, then a generic “try re-exporting… or check the browser console (F12)” toast. Guest copy should not send people to F12. | `evidence/fake-video.jpg` | Use the same “this file isn’t a readable video” pattern as the text-file rejection. |
| P3-4 | “Sound added” toasts can stack across runs in one session. | `now/px247-gaps.json` run toasts | Dismiss the previous success toast before a new job, and do not toast at remain 0 (see P1-1). |
| P3-5 | No YouTube walkthrough (no VideoObject, no embed, tool id missing from `ToolVideoEmbed`). No blog post (all tried `/blog/…` slugs 404). “More from Video Tools” omits Voice Recorder (named in the FAQ) and Video Studio (same audio engine). | `live/jsonld/`, probe `youtube: []` | Add a Professional-priced walkthrough, a short editorial post, and sibling links. |
| P3-6 | Banned-word scan flags on the visible page (cite only): `free-token`, `ad-free`, `unlimited`. They sit in the usage strip and footer, not in the tool H1. Footer also uses workflow / premium product wording. | `now/probe.json` `bannedFlags` | Reuse the approved Professional Tools / trial-uses phrasing in the strip. |

## Not defects

- Reset returns to the empty drop zone and clears Mix/Replace, fades, delay, loop, volume, and both files. Unlike #246, Reset works.
- Fake audio is rejected with “This file could not be read as sound. Try MP3, M4A, WAV or OGG.” and Make is disabled.
- A non-video text file is rejected with a toast and is not accepted as the video.
- MP3, WAV (48 kHz stereo), AAC (32 kHz), OGG, and M4A all produce a 2.000 s MP4, `libx264` picture copied (source h264 sha256 `ae440edb06b3d4ca3efa597cdac2abed2300799829921c1c21718fb06caa4492` unchanged), audio `aac` LC stereo 44.1 kHz ~192 kb/s.
- Longer audio is cut to the video length; shorter audio can loop; delay + fade + 50% volume produced a leading ~0.62 s silence and a quieter mix (`fade-delay-vol.mp4` mean −34.4 dB).
- Firefox replace output is byte-identical to Chromium (`51645` bytes, sha256 `cec30fcfd3f4e51e76339e90ccfe726694d40bfc933f8802c38388f87b0859c5`).
- axe wcag2a/wcag2aa: 0 violations.
- Quick Buy (Day Pass) shows `$1` and an email field only; no card was opened or submitted.
- FAQ matches live behaviour, including “video length never changes” and H.264/HEVC stream copy.
