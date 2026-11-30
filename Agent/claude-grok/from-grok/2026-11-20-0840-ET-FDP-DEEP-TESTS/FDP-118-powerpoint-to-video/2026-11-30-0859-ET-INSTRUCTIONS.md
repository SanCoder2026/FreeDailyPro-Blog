Sent: 2026-11-30 08:59 ET

# Instructions and notes (2026-11-30 08:59 ET)

- Tool #118 of TEST-ORDER.md (C12), after #117. Decks and findings reused from #115–#117; new decks A01 (audio + p14 timings), V01 (embedded video) and music files M01–M05 from scripts/make118.py and ffmpeg.
- Rules kept: no Admin, no sign-in, no card/payment, no ads clicked, no API/MCP testing, no site or repo changes, guest/fresh temp profiles, only own windows closed. Times from box `date` (ET). deviceId, Stripe IDs, OAuth parameters redacted.
- **Sim/dom**: pool 0/10 all session. MP4s are the player's blob (same bytes as the Download blob, `sameAsImg:true`). Charging from code. Reruns in RERUN-AFTER-RESET.md; sign-in items in SIGNIN-NEEDED.md.
- **Harness notes**: the first main run hung after K02 (a cap dialog left open, then the browser closed during A01); fixed (close dialogs, screenshot timeouts) and resumed, keeping finished cases (`live/main/result-part1.json` holds the first part's network log, incl. the X01 tracker requests). Cases with no size set keep the last size picked (the tool keeps the size between files), so W01–A01 are 480p. B02 first stopped on the brief "no slides" alert while the 87 MB deck loaded; rerun as `live/big`. `ms` is tool time from click to player; `total` includes harness waits.
- **Colour**: measured three ways – ffmpeg decode as tagged, ffmpeg forced BT.709, and real playback in Chrome/Chromium/Firefox/WebKit test pages (px118-play.js, served locally via page.route, nothing sent to the site). The fix test in analysis/colourfix is approximate (our JPEG input, ffmpeg 7.1 not ffmpeg.wasm).
- **WebKit**: Playwright WebKit and iPhone 13 emulation; confirm F5 on a real device.
- **Platform limits**: X help ("How to share and watch videos on X"), LinkedIn help a7486279, WhatsApp help ("Can't send longer videos"), read 2026-11-30. No uploads to any platform were made.
- **Zip**: large MP4s left out (listed with sha256 in evidence/MANIFEST-excluded.json); key small MP4s kept; frames as JPEG.
- **#117 correction** shipped separately as FDP-117-powerpoint-to-images-2026-11-30-v2.zip.
