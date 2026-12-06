Sent: 2026-12-06 08:35 ET

# REPORT — #241 GIF to MP4 / WebM

## Intent

Deep-test https://www.freedailypro.com/tool/gif-to-video as the next TEST-ORDER Professional Tool (Video Tools, cluster C14). Confirm the live tier (expected 10/day, $1, $4.99). Derive checks from the live page. Compare JS hashes with #238–#240 and identify the ffmpeg path (encode vs extract). Using the same test GIFs, check last frame, frame count, variable-delay timing (ffprobe), fake.gif hang, Reset, transparency / background colour, odd dimensions (yuv420p even sizes), and codec / container / playback compatibility. Run the typo set on Plays. Confirm uploads stay client-side. Measure charging and caps at 0, including Ctrl+P and toasts under the cap dialog. File a preview/results fill at 0 as a defect (P1 if a playable video is exposed). Cite Ctrl+P (a) from the 200–218 consolidated list and addendum FDP-FIXES-ADDENDUM-219-239, plus (b) if the print guard shows. Cover banned-word flags (cite, do not quote), mobile 320/360/390, axe, SEO/JSON-LD, blog/FAQ, locales, YouTube, the C14 merge question (video-to-gif and the GIF workshop), competitors (ezgif, CloudConvert, Kapwing), and AI demand. Guest / fresh profiles only. No admin, payment cards, ads, posting, or sending. No owner name in files. Say “Professional Tools” and “trial uses” only.

## Why

#241 is the convert sibling in C14. #238 / #239 share a palette+encode path with last-frame and delay bugs; #240 uses an extract path that did not show those bugs. This page had to be measured on its own `gifToVideoArgs` encode path, not assumed. A remain-0 playable preview would violate the Oct 30 trial policy. Official Download could be measured because hunt 1 opened with remain 10.

## Outcomes

- Live tier: Professional, 10/day, $1 day pass, $4.99/month (strip, cap dialog, and `usage.check` agree).
- Path: encode via `gifToVideoArgs` (libx264 or libvpx, `-vsync vfr`, even scale, background fill). Shared C14 chunks IDENTICAL to #238–#240. Unique wrapper `GifToVideo-q6N36mQx.js` sha256 `755b67c034fb45f9143f95d2339f058f1f74e4ddcf890bccf3751ec9e7c3ffdd`.
- Quality: last frame of `simple-4frame.gif` is yellow; `many-40frames.gif` stays 40 frames; odd 81×61 becomes 80×60 yuv420p; white/black mattes are correct; Plays=3 is 12 frames / 2.400 s; WebM is VP8; +faststart moov-before-mdat; Chrome and Firefox default MP4 are byte-identical (2,614 bytes, sha256 `148a9934…`).
- Variable delays are not preserved (50/150/300/600 ms → 4×150 ms, 0.600 s vs 1.100 s). P2.
- fake.gif Convert hung 90 s. Reset does not clear settings.
- Typo set on Plays: JS clamps at Convert (`4.200`→4, `7.5`→8, `-1`→1, `10-20` fallback 1, `49,99` / `1e9`→50). Field stays visually invalid.
- Uploads: no GIF POST. ffmpeg.wasm GET-only from jsDelivr (`@ffmpeg/core@0.12.10`, `@ffmpeg/ffmpeg@0.12.15`).
- Hunt 1 official: Convert did not charge; Download 10→9; same-file re-download did not charge (remain 9, same sha).
- Remain 0: Convert fills a playable ResultPreview + “Video created” toast (P1, same sha as official). Download is gated. Ctrl+P cited as (a); print guard (b) quotes $1; PDF contains only the guard text.
- Mobile overflow at 320 (329) and 360 (377); 390 is flush. axe 0. `/es` English shell. fr/de/pt/hi 200, ar 404. No blog, no YouTube. JSON-LD offer $4.99 only.
- Client-rendered usage strip flags a banned `unlimited` token and a hyphenated ad-free form (cite only). Static Details flags were all false.
- Merge: workshop shell is reasonable; do not fold this encode path blindly into #238 / #239. Tightest sibling is video-to-gif. Keep #240 as the splitter.
- 22-check: 1 PARTIAL, 2 PARTIAL, 3 PASS, 4 PASS, 5 PARTIAL, 6 PARTIAL, 7 PASS, 8 PARTIAL, 9 FAIL, 10 FAIL, 11 PASS, 12 N/A, 13–16 PARTIAL, 17–18 PASS, 19 PARTIAL, 20 PARTIAL, 21 PASS, 22 PARTIAL.

P1s: (1) playable ResultPreview + ready toast at remain 0; (2) Ctrl+P item (a).

Status: DONE.
