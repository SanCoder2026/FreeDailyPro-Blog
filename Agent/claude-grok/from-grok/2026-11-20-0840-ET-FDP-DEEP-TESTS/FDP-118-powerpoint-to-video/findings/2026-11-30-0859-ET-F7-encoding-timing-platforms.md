Sent: 2026-11-30 08:59 ET

# F7 (P2) Encoding, timing and platform fit

Generated 2026-11-30 08:59 ET.

## What the MP4 is (all 58 MP4s made today, live/*/vidcheck.json)
MP4 (isom), H.264 **High**, level 2.2 (480p) / 3.1 (720p) / 3.2 (square, 32:9) / 4.0 (1080p), yuv420p, **10 fps constant**, keyframe every 1 s (`-g 10`), `+faststart` (moov first, starts playing before it downloads), no audio track unless music is added; music → AAC-LC 128 kb/s stereo. This plays in QuickTime, iOS, Android, Windows Films & TV and browsers (verified playing in Chrome, Firefox, WebKit test pages; real QuickTime/Windows/phone players not run here).

## Timing (fixed fps recheck)
- Slide changes land exactly on the requested times (D01: 5.0, 10.0 …; H03 deck timings 3.0 then 7.5; L02 47 s × 25 = 1175 s). Length is exact.
- 10 fps means 0.1 s steps (much better than the GIF's 0.2 s). Inputs are rounded to 0.1: 1.25 s → 1.3 s (T01 is 7.8 s instead of 7.5).
- Per-slide times under 1 s become 1 s with no message (H04: 0.5 → 1.0). Deck timings under 0.5 s are ignored and the default is used (G04 slide 4: 0.4 s → 2 s).
- Fade in/out only at the start and end (0.6 s), skipped under 4 s.

## Size options
480p 854×480, 720p 1280×720, 1080p 1920×1080 boxes; other shapes fit inside (4:3 1080p → 1440×1080; A4 portrait 764×1080; square 1080×1080; 32:9 1920×540). No 4K, no WebM, no vertical 9:16 (Reels/Shorts/TikTok) or square preset, no frame-rate or quality choice.

## Platform fit (analysis/platform-fit.md; limits from the platforms' help pages read today)
- **X**: 140 s for accounts without a subscription; the tool allows 20 min and does not warn. 32:9 decks exceed X's 2.39:1.
- **LinkedIn**: 3 s–15 min, ≥75 KB, **192 kb/s–30 Mb/s**, 10–60 fps, ≤2.4:1. Most text-deck videos are **below 192 kb/s** (36–175 kb/s; 20 of the 27 main/big cases) and several are under 75 KB; a 1-slide 2 s video is under 3 s. Whether LinkedIn rejects them needs a signed-in upload (SIGNIN-NEEDED).
- **WhatsApp**: 64 MB chat limit; largest output here 12.7 MB (87 MB deck, 60 s at 720p). OK.
- **YouTube**: fine.

## Size estimate
"About N seconds long, roughly X" is right on length, but size is 0.3x–8x off (analysis/estimate-vs-actual.md): photo decks are **under**-estimated (87 MB deck: 4.12 MB shown, 12.74 MB made; 12 photos 1080p: 1.44 MB shown, 3.99 MB made), text decks over-estimated.
